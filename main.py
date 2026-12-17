"""Fastest CSV Dedupe Sprint in Node.

The judged entry is one text (at most 1000 characters) at
/output/entry.txt: a short Node program, main.mjs, that
deduplicates CSV rows.  The program below is kept lean but
complete: header once unchanged, exact duplicate data rows
removed keeping first occurrence in original order, rows
compared as whole lines, one trailing empty line ignored,
every output line newline-terminated.  Speed comes from a
single read, one Set lookup per row, and one join/write.
"""

import os
import sys

PROGRAM = """// main.mjs — CSV dedupe: header once, first occurrence wins.
import { chmodSync, readdirSync, readFileSync,
         writeFileSync } from "node:fs";

const name = readdirSync("/input").find((f) => f.endsWith(".in"));
const text = readFileSync("/input/" + name, "utf8");

// Whole lines, compared exactly; drop one trailing empty line
// (the artefact of a final newline), keep any others as rows.
const lines = text.split("\\n");
if (lines.length && lines[lines.length - 1] === "") lines.pop();

const seen = new Set();
const out = [];
for (let i = 0; i < lines.length; i++) {
  const row = lines[i];
  if (i === 0) { out.push(row); continue; } // header, unchanged
  if (!seen.has(row)) { seen.add(row); out.push(row); }
}

// Every output line ends in a newline; empty in, empty out.
const body = out.length ? out.join("\\n") + "\\n" : "";
const dest = "/output/" + name.slice(0, -3) + ".out";
writeFileSync(dest, body, { mode: 0o644 });
chmodSync(dest, 0o644);
"""


def build_entry():
    """Return the judged program text."""
    return PROGRAM


def main():
    text = build_entry()
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    assert "main.mjs" in text
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
