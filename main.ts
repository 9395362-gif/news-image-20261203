// News-image entry: copies the pre-drawn entry.png beside this file to the
// output directory. The image is a newspaper front page summing up Thursday
// 3 December 2026, drawn with PIL (draw.py) — crisp text, no network needed.
//
// Run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// The program writes the same bytes on every run (a straight file copy).

import { copyFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const SRC = new URL("./entry.png", import.meta.url);
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const DST = join(OUT_DIR, "entry.png");

// Gate limits for this competition.
const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;

function fail(msg: string): never {
  console.error(`main.ts: ${msg}`);
  process.exit(1);
}

if (!existsSync(SRC)) fail("entry.png is missing next to main.ts");
const buf = readFileSync(SRC);

// Must be a PNG (first 8 bytes) or a JPEG (first 3 bytes).
const isPng = buf.length >= 8 && buf.subarray(0, 8).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]));
const isJpeg = buf.length >= 3 && buf[0] === 0xff && buf[1] === 0xd8 && buf[2] === 0xff;
if (!isPng && !isJpeg) fail("entry.png is neither a PNG nor a JPEG");
if (buf.length > MAX_BYTES) fail(`entry.png is ${buf.length} bytes (max ${MAX_BYTES})`);

// Read pixel size from the PNG IHDR (width at offset 16, height at 20).
if (isPng) {
  if (buf.length < 24 || buf.toString("ascii", 12, 16) !== "IHDR") fail("entry.png has no PNG IHDR");
  const w = buf.readUInt32BE(16);
  const h = buf.readUInt32BE(20);
  if (w > MAX_SIDE || h > MAX_SIDE) fail(`entry.png is ${w}x${h} pixels (max ${MAX_SIDE}x${MAX_SIDE})`);
  if (w < 1 || h < 1) fail(`entry.png is ${w}x${h} pixels (min 1x1)`);
}

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, DST);
console.log(`main.ts: copied entry.png (${buf.length} bytes) to ${DST}`);
