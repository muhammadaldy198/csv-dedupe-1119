// CSV dedupe: one pass, Set of whole lines, first wins.
// Header is first line, kept once, order preserved.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';

const inDir = process.env.MAKEFUN_INPUT_DIR || '/input';
const outDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';

for (const name of readdirSync(inDir)) {
  if (!name.endsWith('.in')) continue;
  const lines = readFileSync(join(inDir, name), 'utf8').split('\n');
  if (lines.at(-1) === '') lines.pop();
  const seen = new Set();
  const kept = [];
  for (const line of lines) {
    if (!seen.has(line)) {
      seen.add(line);
      kept.push(line);
    }
  }
  writeFileSync(join(outDir, name.slice(0, -3) + '.out'),
    kept.join('\n') + '\n');
}
