"""Write the Node CSV-dedupe program judged in this competition."""

import os

PROGRAM = r'''// main.mjs — CSV dedupe: header once, first occurrence wins.
import { readFileSync, writeFileSync, readdirSync } from "node:fs";

// <id> from argv, else every /input/<id>.in present.
const ids = process.argv[2]
  ? [process.argv[2].replace(/\.in$/, "")]
  : readdirSync("/input").filter((f) => f.endsWith(".in"))
      .map((f) => f.slice(0, -3));

for (const id of ids) {
  // Drop final newline + one trailing empty line (LF/CRLF).
  const text = readFileSync(`/input/${id}.in`, "utf8")
    .replace(/\r?\n(\r?\n)?$/, "");
  if (!text) {
    writeFileSync(`/output/${id}.out`, "");
    continue;
  }
  const [header, ...rows] = text.split(/\r?\n/); // LF out, CRLF tolerated
  const seen = new Set();
  const kept = [header];
  for (const row of rows) {
    const size = seen.size;
    seen.add(row); // one lookup: size grows only on first sight
    if (seen.size !== size) kept.push(row);
  }
  writeFileSync(`/output/${id}.out`, kept.join("\n") + "\n");
}
'''


def main() -> None:
    assert 1 <= len(PROGRAM) <= 1000, len(PROGRAM)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PROGRAM)


if __name__ == "__main__":
    main()
