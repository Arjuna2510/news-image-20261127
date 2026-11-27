import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { join, resolve, isAbsolute } from "node:path";
import { fileURLToPath } from "node:url";

const entryDir = fileURLToPath(new URL(".", import.meta.url));
const source = join(entryDir, "entry.png");

if (!existsSync(source)) {
  console.error(`error: entry.png is missing at ${source}`);
  process.exit(1);
}

const envDir = process.env.MAKEFUN_OUTPUT_DIR;
let outputDir: string;
if (envDir && envDir.length > 0) {
  outputDir = isAbsolute(envDir) ? envDir : resolve(entryDir, envDir);
} else {
  outputDir = join(entryDir, "output");
}

mkdirSync(outputDir, { recursive: true });

const destination = join(outputDir, "entry.png");
copyFileSync(source, destination);

const sourceSize = statSync(source).size;
if (!existsSync(destination) || statSync(destination).size !== sourceSize) {
  console.error(
    `error: output verification failed for ${destination} (expected ${sourceSize} bytes)`,
  );
  process.exit(1);
}
console.log(`${destination} (${sourceSize} bytes)`);
