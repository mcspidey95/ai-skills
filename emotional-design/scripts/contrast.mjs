#!/usr/bin/env node
// WCAG 2.2 AA contrast checker for Phase 2 color tokens (before writing CSS).
//   node contrast.mjs "#111111:#f7f5f0" "#5c5c5c:#f7f5f0:muted" "#ffffff:#2563eb:ui"
//   role suffix: body (default, >= 4.5:1) | large (>= 3.0:1) | ui (>= 3.0:1)
//   exit code 1 if any pair fails its threshold.
const args = process.argv.slice(2);
if (!args.length) {
  console.error('usage: node contrast.mjs "<fg>:<bg>[:body|large|ui]" [...]');
  process.exit(1);
}

const parseHex = (h) => {
  const s = h.trim().replace(/^#/, '');
  if (!/^[0-9a-f]{3}$|^[0-9a-f]{6}$/i.test(s)) {
    throw new Error(`Invalid hex color: ${h}`);
  }
  const full = s.length === 3 ? s.split('').map((c) => c + c).join('') : s;
  return [0, 2, 4].map((i) => parseInt(full.slice(i, i + 2), 16));
};

const lum = ([r, g, b]) => {
  const ch = [r, g, b].map((v) => {
    const c = v / 255;
    return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4;
  });
  return 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2];
};

const ratio = (a, b) => {
  const l1 = lum(parseHex(a));
  const l2 = lum(parseHex(b));
  return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
};

const need = { body: 4.5, large: 3.0, ui: 3.0 };
let failed = 0;

for (const raw of args) {
  const [fg, bg, role = 'body'] = raw.split(':');
  if (!fg || !bg || !(role in need)) {
    console.error(`FAIL  invalid spec "${raw}" (expected fg:bg[:body|large|ui])`);
    failed++;
    continue;
  }
  try {
    const r = ratio(fg, bg);
    const min = need[role];
    const ok = r >= min;
    if (!ok) failed++;
    console.log(`${ok ? 'PASS' : 'FAIL'}  ${fg} on ${bg}  [${role}]  ${r.toFixed(2)}:1 (needs >= ${min}:1)`);
  } catch (e) {
    console.error(`FAIL  ${raw}: ${e.message}`);
    failed++;
  }
}

process.exit(failed ? 1 : 0);
