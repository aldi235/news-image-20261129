// THE WORLD TODAY — Sunday 29 November 2026.
// Entry program for the make.fun competition news-image-20261129.
// It places the pre-rendered front page (entry.png, built at authoring
// time by draw_news.py) into the grader's output directory, checking
// first that the file is a whole 1024x1024 PNG under the 1 MiB cap.
// Runs on Node 22 with the standard library only; no network, no deps.
import { copyFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1048576;
const EXPECTED_W = 1024;
const EXPECTED_H = 1024;

const repoRoot = resolve(fileURLToPath(import.meta.url), "..");
const sourcePath = join(repoRoot, "entry.png");
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const targetPath = join(outputDir, "entry.png");

function abort(reason: string): never {
  console.error(`news-image-20261129: ${reason}`);
  process.exit(1);
}

// Validation covers the whole file, not just the header: signature,
// size cap, IHDR dimensions and colour format, and the closing IEND
// chunk, so a truncated or corrupted image can never reach the judge.
function checkImage(image: Buffer): void {
  if (image.length < PNG_MAGIC.length + 25) {
    abort(`image too short to be a PNG (${image.length} bytes)`);
  }
  if (!image.subarray(0, 8).equals(PNG_MAGIC)) {
    abort("bundled image does not start with the PNG signature");
  }
  if (image.length > MAX_BYTES) {
    abort(`image is ${image.length} bytes, above the ${MAX_BYTES} byte cap`);
  }
  // Width and height live in the IHDR chunk: 4-byte length, "IHDR",
  // then 13 bytes of data starting with width and height, big-endian.
  const ihdrLength = image.readUInt32BE(8);
  const ihdrType = image.toString("latin1", 12, 16);
  if (ihdrType !== "IHDR" || ihdrLength !== 13) {
    abort("bundled image has no valid IHDR chunk");
  }
  const width = image.readUInt32BE(16);
  const height = image.readUInt32BE(20);
  if (width !== EXPECTED_W || height !== EXPECTED_H) {
    abort(`image is ${width}x${height}, expected ${EXPECTED_W}x${EXPECTED_H}`);
  }
  const bitDepth = image[24];
  const colourType = image[25];
  if (bitDepth !== 8 || (colourType !== 2 && colourType !== 6)) {
    abort(`unsupported PNG: bit depth ${bitDepth}, colour type ${colourType}`);
  }
  // A whole PNG ends with a 12-byte IEND chunk: length 0, "IEND", CRC.
  if (image.length < 12 || image.toString("latin1", image.length - 8, image.length - 4) !== "IEND") {
    abort("bundled image has no closing IEND chunk");
  }
}

if (!existsSync(sourcePath)) {
  abort(`cannot find bundled image at ${sourcePath}`);
}

const image = readFileSync(sourcePath);
checkImage(image);

mkdirSync(resolve(outputDir), { recursive: true });
copyFileSync(sourcePath, targetPath);

const written = readFileSync(targetPath);
if (!written.equals(image)) {
  abort("output file differs from the bundled image");
}
console.log(
  `news-image-20261129: wrote ${targetPath} (${written.length} bytes, ` +
    `${EXPECTED_W}x${EXPECTED_H} PNG, byte-identical to source)`,
);
