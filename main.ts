// make.fun news-image-20261203 — "THE WORLD IN ONE DAY".
// A one-page broadsheet front page for Thursday 3 December 2026, drawn in
// code (see gen.py) and shipped as entry.png beside this file. The picture
// sums up the day's world news: Kyiv under fire, Kim's state visit to
// Beijing, Iran's reported use of Starlink, the UN report on Lebanon, the
// US Supreme Court weighing rifle bans, and the EU boarding a suspected
// Russian shadow-fleet ship.
//
// This program copies that image to /output/entry.png, deterministically:
// same bytes on every run, no network, no clock, no environment reads
// beyond the output directory the grader provides.
//
// Local check:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const IMAGE = new URL('./entry.png', import.meta.url);

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(IMAGE, join(OUT_DIR, 'entry.png'));


// --- gate self-check: warn on stderr if entry.png breaks the gate limits ---
// (The gate itself refuses such a file; this only surfaces it locally.)
// A PNG is recognised by its 8-byte signature; its size comes from IHDR.
import { closeSync, fstatSync, openSync, readSync } from 'node:fs';

const PNG_SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const fd = openSync(IMAGE, 'r');
try {
  const size = fstatSync(fd).size;
  const head = Buffer.alloc(24);
  readSync(fd, head, 0, 24, 0);
  const isPng = PNG_SIG.every((v, i) => head[i] === v);
  const width = isPng ? head.readUInt32BE(16) : 0;
  const height = isPng ? head.readUInt32BE(20) : 0;
  if (!isPng) console.error('main.ts: entry.png is not a PNG');
  if (size > 1048576) console.error(`main.ts: entry.png is ${size} bytes (max 1048576)`);
  if (width > 1024 || height > 1024) console.error(`main.ts: entry.png is ${width}x${height} (max 1024x1024)`);
} finally {
  closeSync(fd);
}
