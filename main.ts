// Entry point for the news-image-20261129 submission.
//
// Copies the pre-rendered entry.png into $MAKEFUN_OUTPUT_DIR using only
// the Node standard library, after validating the file is a real
// 1024x1024 PNG under the 1 MiB size cap. The copy is then checked to be
// byte-identical to the source, so the run is deterministic.
//
// Run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_SIGNATURE = Buffer.from([
  0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a,
]);
const MAX_BYTES = 1024 * 1024;
const EXPECTED_WIDTH = 1024;
const EXPECTED_HEIGHT = 1024;

function fail(message: string): never {
  throw new Error(`entry check failed: ${message}`);
}

function sha256Hex(data: Buffer): string {
  return createHash("sha256").update(data).digest("hex");
}

function main(): void {
  const here = dirname(fileURLToPath(import.meta.url));
  const sourcePath = join(here, "entry.png");
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
  const destPath = join(outDir, "entry.png");

  if (!existsSync(sourcePath)) {
    fail(`entry.png not found next to main.ts (${sourcePath})`);
  }
  const data = readFileSync(sourcePath);

  if (data.length > MAX_BYTES) {
    fail(`entry.png is ${data.length} bytes, over the 1 MiB cap`);
  }
  if (data.length < 8 || !data.subarray(0, 8).equals(PNG_SIGNATURE)) {
    fail("entry.png does not start with the PNG signature");
  }

  const width = data.readUInt32BE(16);
  const height = data.readUInt32BE(20);
  if (width !== EXPECTED_WIDTH || height !== EXPECTED_HEIGHT) {
    fail(`entry.png is ${width}x${height}, expected 1024x1024`);
  }

  // A well-formed PNG ends with a 12-byte IEND chunk: zero length,
  // the ASCII type "IEND", and its CRC. Reject truncated files.
  if (data.length < 12) {
    fail("entry.png is too short to hold an IEND chunk");
  }
  const tail = data.subarray(data.length - 12);
  if (tail.readUInt32BE(0) !== 0 || tail.subarray(4, 8).toString("ascii") !== "IEND") {
    fail("entry.png does not end with a valid IEND chunk");
  }

  mkdirSync(outDir, { recursive: true });
  writeFileSync(destPath, data);

  const copied = readFileSync(destPath);
  if (!copied.equals(data)) {
    fail("copied entry.png differs from the source");
  }

  console.log(`entry.png OK: ${width}x${height}, ${data.length} bytes`);
  console.log(`sha256: ${sha256Hex(data)}`);
  console.log(`copied to ${destPath} (byte-identical)`);
}

main();
