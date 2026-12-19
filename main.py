# CSV dedupe sprint entry: writes the Node program text.
# One pass, Set of whole lines, first occurrence wins,
# header printed once unchanged, order preserved.
# Trailing empty line ignored, every output line ends LF.
import os

CODE = """import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
for (const name of readdirSync('/input')) {
  if (!name.endsWith('.in')) continue;
  const lines = readFileSync(join('/input', name), 'utf8').split('\\n');
  if (lines.at(-1) === '') lines.pop();
  const seen = new Set();
  const kept = [];
  for (const line of lines) {
    if (!seen.has(line)) { seen.add(line); kept.push(line); }
  }
  writeFileSync(join('/output', name.slice(0, -3) + '.out'),
    kept.join('\\n') + '\\n');
}
"""


def main():
    outdir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w") as fh:
        fh.write(CODE)


main()
