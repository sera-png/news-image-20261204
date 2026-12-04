// news-image-20261204 entry, version 2 (Node 22, standard library only).
// The image is entry.png beside this file; the program copies it to
// /output/entry.png (or $MAKEFUN_OUTPUT_DIR when set) byte for byte.
// No network, no randomness: every run writes identical bytes.
//
// v2: 24 dated stories of Friday 4 December 2026 across six continents,
// a schematic world map with numbered story dots, and a date-check line.
// The image is drawn by gen_v2.py (Python/PIL, deterministic) from reports
// published on 4 December 2026; this program only copies the finished PNG.
//
// Local check:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = new URL("./entry.png", import.meta.url);
const dst = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);

// Sanity-check what was copied: PNG signature plus IHDR size, so a
// truncated or non-PNG file is reported on stderr instead of silently passed.
const head = readFileSync(dst);
const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!pngSig.every((v, i) => head[i] === v)) {
  console.error("entry.png is not a PNG file");
  process.exit(1);
}
const width = head.readUInt32BE(16);
const height = head.readUInt32BE(20);
if (head.length > 1048576 || width > 1024 || height > 1024) {
  console.error(`entry.png is ${head.length} bytes, ${width}x${height} (max 1048576 bytes, 1024x1024)`);
  process.exit(1);
}
console.log(`copied entry.png (${head.length} bytes, ${width}x${height}) to ${dst}`);

// Determinism guard: the output must be byte-identical to the source image,
// so repeated runs (the grader runs the program twice) always agree.
const sourceBytes = readFileSync(src);
if (!head.equals(sourceBytes)) {
  console.error("copied entry.png differs from the source image");
  process.exit(1);
}
const sha = createHash("sha256").update(head).digest("hex");
console.log(`sha256 ${sha}`);
