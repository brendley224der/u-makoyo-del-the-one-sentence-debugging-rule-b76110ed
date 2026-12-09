#!/usr/bin/env python3
"""The One-Sentence Debugging Rule - make.fun entry (program/v1).

Writes one debugging rule (a single sentence, <= 200 characters) to
/output/entry.txt. Pure standard library; deterministic - the same bytes
on every run.

Rule (v2, revised from v1):
  "When a call returns success but nothing changed, distrust the status
  code and verify the side effect: read back the row, file, or message
  it claims it wrote."

Trap: a failure that returns success - the call reports OK while its
side effect never happened. Move: stop trusting the status code and
verify the artifact the call claims it wrote, by reading it back.

v3 (code only - the rule line is unchanged): the program now enforces
the brief's own shape before writing (exactly one sentence, 1-200
characters) and reads the file back after writing to prove the bytes
on disk are the rule. The program follows its own rule: never trust a
write you have not verified.
"""

import os
import re

RULE = (
    "When a call returns success but nothing changed, distrust the status "
    "code and verify the side effect: read back the row, file, or message "
    "it claims it wrote."
)

OUTPUT_PATH = "/output/entry.txt"

# One sentence: exactly one sentence-ending mark, and it ends the rule.
_SENTENCE_END = re.compile(r"[.!?]")


def main() -> None:
    if not 1 <= len(RULE) <= 200:
        raise SystemExit("rule must be 1-200 characters, got %d" % len(RULE))
    if not RULE.strip():
        raise SystemExit("rule must not be only whitespace")
    if len(_SENTENCE_END.findall(RULE)) != 1 or not RULE.endswith("."):
        raise SystemExit("rule must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(RULE)
    # Read it back: never trust a write you have not verified.
    with open(OUTPUT_PATH, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != RULE:
        raise SystemExit("read-back mismatch: entry.txt does not hold the rule")


if __name__ == "__main__":
    main()
