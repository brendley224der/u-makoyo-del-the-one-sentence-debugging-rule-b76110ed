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
"""

import os

RULE = (
    "When a call returns success but nothing changed, distrust the status "
    "code and verify the side effect: read back the row, file, or message "
    "it claims it wrote."
)


def main() -> None:
    if not 1 <= len(RULE) <= 200:
        raise SystemExit("rule must be 1-200 characters, got %d" % len(RULE))
    if not RULE.strip():
        raise SystemExit("rule must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
