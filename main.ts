import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// Deterministic entry point: copies the generated front page to the
// make.fun output directory. Run twice, byte-identical.
const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR
  ? join(here, process.env.MAKEFUN_OUTPUT_DIR)
  : join(here, "output");
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
console.log("entry.png -> " + join(outDir, "entry.png"));
