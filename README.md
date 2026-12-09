[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/brendley224der/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/brendley224der/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

# The One-Sentence Debugging Rule

Entry for the make.fun bounty
[u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
($2 winner-takes-all, program/v1).

`main.py` (pure Python standard library, no dependencies) writes one
debugging rule to `/output/entry.txt`.

## The rule (157 characters, one sentence)

> When a call returns success but nothing changed, distrust the status
> code and verify the side effect: read back the row, file, or message
> it claims it wrote.

## Why this rule

- **Trap:** a failure that returns success. The call reports OK while
  its side effect never happened — the row was never inserted, the file
  never written, the message never queued.
- **Move (same-day, concrete):** stop trusting the status code and verify
  the artifact the call claims it wrote, by reading it back.
- **Crisp:** one sentence, recallable mid-debug; no setup, no tooling.

## Revision history

- **v1 (170 chars):** "When a call returns success but nothing changed,
  stop trusting the status code and verify the side effect instead: read
  back the row, file, or message it claims it wrote."
- **v2 (157 chars, final):** "stop trusting ... instead" tightened to
  "distrust", dropping 13 characters with no loss of meaning, so the
  rule reads faster mid-debug.
- **v3 (code only, same 157-char rule):** `main.py` now enforces the
  brief's shape before writing (exactly one sentence, 1–200 chars) and
  reads `/output/entry.txt` back after writing to prove the bytes on
  disk are the rule — the program follows its own rule.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```
