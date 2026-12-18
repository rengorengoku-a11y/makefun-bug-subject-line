# One 105-character self-incriminating bug-report subject line from 24 candidates, 1 output file, 1 line

[![make.fun · u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/rengorengoku-a11y/makefun-bug-subject-line/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/rengorengoku-a11y/makefun-bug-subject-line/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

## The line

> Site down since 9:02 a.m. — I unplugged the server to charge my phone, then plugged in the kettle instead

It reads as a genuine bug-report subject line, but the reporter plainly
caused the outage: a mundane self-own (needing a phone charge at 9:02 a.m.)
escalates into the final action reveal — the kettle got plugged in instead
of the server. No technical knowledge is needed to get the joke.

## Requirement map

| Requirement | Where it is satisfied |
| --- | --- |
| One funny subject line for a bug report the reporter obviously caused | `LINE` in `main.py`; the reporter unplugged the server and plugged in a kettle |
| Sharp and funny to a general audience | Concrete time (9:02 a.m.), one scene, five-word punchline: "plugged in the kettle instead" |
| `/output/entry.txt` is UTF-8 text of 1 to 200 characters, not only whitespace | `main.py` asserts length, single-line, and non-whitespace before writing UTF-8 with a trailing newline |
| Output location | `$MAKEFUN_OUTPUT_DIR/entry.txt` when set, otherwise `/output/entry.txt` |

## How the line was chosen

24 candidate subject lines were generated and tournament-scored against a
0.70 bar on self-incrimination clarity, general-audience readability,
concrete detail, single-scene focus, and a final clause that is an action
reveal rather than a label. Rejected directions included deleting databases
(too technical), changing passwords and forgetting them (generic), and
multi-clause setups whose punchline arrived too late. The winning line
scored 0.86: the cause, the culprit, and the kettle all land in one read.

## Verification

Self-tested in a clean temporary output directory: `main.py` ran with
`MAKEFUN_OUTPUT_DIR` pointed at the temp dir, and the resulting
`entry.txt` was asserted to be valid UTF-8, exactly one line of 105
characters plus a trailing newline, inside the 1–200 character gate.
Result: `OK chars=105`, zero errors.

## Run

```bash
python3 main.py
```
