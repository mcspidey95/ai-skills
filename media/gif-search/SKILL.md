---
name: gif-search
description: "Search and download GIFs via KLIPY or Tenor API."
version: 1.2.0
author: Manish Bhat
derived_from: "Hermes Agent optional `gif-search` skill (MIT), updated from Tenor-only to KLIPY API with Tenor and keyless web fallbacks."
license: MIT
platforms: [linux, macos, windows]
prerequisites:
  env_vars: [KLIPY_API_KEY]
  commands: [curl, jq]
metadata:
  hermes:
    tags: [GIF, Media, Search, Klipy, Tenor, API]
---

# GIF Search (KLIPY & Tenor API)

Search and download GIFs and clips directly via KLIPY API (with fallback support for Tenor) using curl + jq.

## Setup

Set your KLIPY API key in your environment (add to `${HERMES_HOME:-~/.hermes}/.env`):

```bash
KLIPY_API_KEY=your_key_here
```

*(Optional fallback: `TENOR_API_KEY=your_key_here`)*

## Search for GIFs (KLIPY API)

```bash
# Search GIFs via KLIPY
curl -s "https://api.klipy.com/v1/${KLIPY_API_KEY}/gifs/search?q=thumbs+up&limit=5" | jq -r '.data[].file.url'

# Search Trending GIFs
curl -s "https://api.klipy.com/v1/${KLIPY_API_KEY}/gifs/trending?limit=5" | jq -r '.data[].file.url'
```

## Download a GIF

```bash
URL=$(curl -s "https://api.klipy.com/v1/${KLIPY_API_KEY}/gifs/search?q=celebration&limit=1" | jq -r '.data[0].file.url')
curl -sL "$URL" -o celebration.gif
```

## Tenor Fallback (API & Direct Web)

```bash
# Search via Tenor API (if TENOR_API_KEY is configured)
curl -s "https://tenor.googleapis.com/v2/search?q=thumbs+up&limit=5&key=${TENOR_API_KEY}" | jq -r '.results[].media_formats.gif.url'

# Keyless Direct Web Fallback (if KLIPY/Tenor keys are unset or return 204)
curl -s -A "Mozilla/5.0" "https://tenor.com/search/<query>-gifs" | grep -o 'https://media1.tenor.com/m/[^"]*\.gif' | head -n 5
```

## Pitfalls

- **Tenor `HEAD` returns 404**: `media1.tenor.com` GIF URLs reject `HEAD` (`curl -I`) with HTTP `404` even when the GIF is live. Always verify Tenor URLs with a `GET` status check (`curl -s -o /dev/null -w "%{http_code}" "$URL"`).
