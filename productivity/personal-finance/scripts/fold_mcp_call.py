#!/usr/bin/env python3
"""Minimal stdlib MCP client for Fold (streamable HTTP).

Use when the fold MCP tools are not registered in the current session
(e.g. after a mid-session re-auth) but ~/.hermes/mcp-tokens/fold.json
holds valid tokens.

Usage:
  python3 fold_mcp_call.py list
  python3 fold_mcp_call.py schema get_spending_summary
  python3 fold_mcp_call.py call get_spending_summary '{"month":12,"year":2026}'

Importable:
  from fold_mcp_call import Fold, text_of
  f = Fold().init()
  print(text_of(f.call("get_total_balance", {})))
"""
import json
import os
import sys
import time
import urllib.error
import urllib.request

TOKEN_DIR = os.path.expanduser(os.environ.get("MCP_TOKEN_DIR", "~/.hermes/mcp-tokens"))
URL = os.environ.get("FOLD_MCP_URL", "https://mcp.fold.money/mcp")
UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


def _load(name):
    with open(os.path.join(TOKEN_DIR, name)) as f:
        return json.load(f)


def _save(name, data):
    path = os.path.join(TOKEN_DIR, name)
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(data, f)
    os.replace(tmp, path)


def _post(url, payload, headers):
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode(), headers=headers, method="POST"
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.status, dict(r.headers), r.read().decode()


def refresh():
    """Refresh the access token. Raises RuntimeError on a dead refresh token."""
    tok = _load("fold.json")
    client = _load("fold.client.json")
    meta = _load("fold.meta.json")
    endpoint = meta.get("token_endpoint", "https://mcp.fold.money/oauth/token")
    body = {
        "grant_type": "refresh_token",
        "refresh_token": tok["refresh_token"],
        "client_id": client["client_id"],
    }
    try:
        _, _, text = _post(
            endpoint,
            body,
            {"Content-Type": "application/json", "User-Agent": UA},
        )
    except urllib.error.HTTPError as e:
        detail = e.read().decode()[:300]
        raise RuntimeError(
            f"Fold token refresh failed ({e.code}): {detail}\n"
            "If this is invalid_grant, run `hermes mcp login fold` and have the "
            "user complete the browser consent, then retry."
        )
    new = json.loads(text)
    tok["access_token"] = new["access_token"]
    if new.get("refresh_token"):
        tok["refresh_token"] = new["refresh_token"]
    tok["expires_at"] = time.time() + new.get("expires_in", 3600)
    _save("fold.json", tok)
    return tok["access_token"]


class Fold:
    def __init__(self):
        self.token = None
        self.session = None
        self._id = 0

    def init(self):
        tok = _load("fold.json")
        if tok.get("expires_at", 0) < time.time() + 60:
            self.token = refresh()
        else:
            self.token = tok["access_token"]
        self._rpc(
            "initialize",
            {
                "protocolVersion": "2025-06-18",
                "capabilities": {},
                "clientInfo": {"name": "fold-mcp-client", "version": "1.0"},
            },
        )
        self._rpc("notifications/initialized", notify=True)
        return self

    def _headers(self):
        h = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "Authorization": f"Bearer {self.token}",
            "User-Agent": UA,
        }
        if self.session:
            h["Mcp-Session-Id"] = self.session
        return h

    def _rpc(self, method, params=None, notify=False):
        self._id += 1
        payload = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            payload["params"] = params
        if not notify:
            payload["id"] = self._id
        req = urllib.request.Request(
            URL,
            data=json.dumps(payload).encode(),
            headers=self._headers(),
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=120) as r:
            sid = r.headers.get("Mcp-Session-Id")
            if sid:
                self.session = sid
            raw = r.read().decode()
        if notify or not raw.strip():
            return None
        # streamable HTTP may answer as an SSE frame
        stripped = raw.lstrip()
        if stripped.startswith("event:") or stripped.startswith("data:"):
            for line in raw.splitlines():
                if line.startswith("data:"):
                    raw = line[5:].strip()
                    break
        return json.loads(raw)

    def call(self, name, args=None):
        return self._rpc("tools/call", {"name": name, "arguments": args or {}})

    def list_tools(self):
        return self._rpc("tools/list", {})


def text_of(resp):
    """Flatten an MCP tools/call response into plain text."""
    if not resp:
        return ""
    if "error" in resp:
        return json.dumps(resp["error"])
    out = []
    for c in resp.get("result", {}).get("content", []):
        if c.get("type") == "text":
            out.append(c.get("text", ""))
    return "\n".join(out)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    cmd = sys.argv[1]
    f = Fold().init()
    if cmd == "list":
        for t in f.list_tools()["result"]["tools"]:
            print(t["name"])
    elif cmd == "schema":
        for t in f.list_tools()["result"]["tools"]:
            if t["name"] == sys.argv[2]:
                print(json.dumps(t.get("inputSchema", {}), indent=2))
                return 0
        print(f"no such tool: {sys.argv[2]}")
        return 1
    elif cmd == "call":
        args = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
        print(text_of(f.call(sys.argv[2], args)))
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
