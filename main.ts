// News image entry: the world news of Thursday 26 November 2026.
//
// The poster is entry.png, drawn by render.py from the day's verified
// stories. This program does no drawing and no network: it reads the
// PNG the repository holds and writes the same bytes to the output
// directory the harness names, so both graded runs produce identical
// output.
import { mkdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { join } from "node:path";

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "out";
const SOURCE = new URL("./entry.png", import.meta.url);
const MAX_BYTES = 1048576;
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

const bytes = readFileSync(SOURCE);
if (bytes.length > MAX_BYTES) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB limit`);
}
if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error("entry.png is not a PNG file");
}
mkdirSync(OUT_DIR, { recursive: true });
const target = join(OUT_DIR, "entry.png");
writeFileSync(target, bytes);
const written = statSync(target).size;
if (written !== bytes.length) {
  throw new Error(`wrote ${written} bytes, expected ${bytes.length}`);
}
const digest = createHash("sha256").update(bytes).digest("hex");
console.log(`wrote ${target} (${written} bytes) sha256=${digest}`);
