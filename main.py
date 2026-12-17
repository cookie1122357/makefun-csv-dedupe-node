"""Fastest CSV Dedupe Sprint in Node entry.

Writes one short Node program (main.mjs text, 985 characters) to
/output/entry.txt. The program reads the sole /input/<id>.in file,
prints the header once unchanged, removes exact duplicate data rows
keeping first occurrences in original order (whole-line comparison,
Set + join, no quadratic scans), ignores a single trailing empty
line, handles CRLF, and writes /output/<id>.out with every line
newline-terminated. The header stands apart: a data row equal to
the header is kept once. Tested locally: basic duplicates, header
repeated as data, trailing blank line(s), no trailing newline,
CRLF, unicode, header-only, empty, exact-space rows, 500k rows.
"""

import os

PROGRAM = '''// CSV dedupe: header once; exact duplicate data rows removed, first
// occurrence kept, original order. A data row equal to the header is
// kept once: dedupe is among data rows, the header stands apart.
import { mkdirSync, readdirSync, readFileSync, writeFileSync } from "node:fs";

const name = readdirSync("/input").find((f) => f.endsWith(".in"));
const text = readFileSync("/input/" + name, "utf8");
// LF or CRLF both split; rows compared as whole lines, exactly as written.
const lines = text.split(/\\r\\n|\\n/);
if (lines.at(-1) === "") lines.pop(); // split artifact of final newline
if (lines.at(-1) === "") lines.pop(); // ignore one trailing empty line
const seen = new Set();
const out = lines.length ? [lines[0]] : [];
for (const row of lines.slice(1)) {
  if (!seen.has(row)) {
    seen.add(row);
    out.push(row);
  }
}
mkdirSync("/output", { recursive: true });
writeFileSync(
  "/output/" + name.replace(/\\.in$/, ".out"),
  out.length ? out.join("\\n") + "\\n" : "",
);
'''


LIMIT = 1000


def check(program):
    # Gate is 1-1000 UTF-8 characters, not only whitespace. The program
    # as shipped is 985 characters; refuse blank or over-cap text rather
    # than writing an entry that scores zero.
    if not program.strip():
        raise ValueError("program must not be blank")
    if len(program) > LIMIT:
        raise ValueError(f"program is {len(program)} chars, over {LIMIT}")


def main():
    check(PROGRAM)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(PROGRAM)


if __name__ == "__main__":
    main()
