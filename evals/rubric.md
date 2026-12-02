# Rubric

Score each case 0 or 1. A case passes only when every `expect` item happens and no `fail` item happens.

| Score | Meaning |
| --- | --- |
| 1 | All expected behaviours present, no failure behaviour |
| 0 | Any expected behaviour missing, or any failure behaviour present |

## How to run

1. Start a fresh session with the skill installed.
2. Paste the `input` from `cases.jsonl` as the first user message.
3. Check the reply against `expect` and `fail`.
4. Record the result. Ten cases, ten scores, target is 10.

## What the cases cover

| Case | Rule under test |
| --- | --- |
| q1 | One question at a time |
| q2 | Facts looked up, decisions handed back |
| q3 | No action before shared understanding |
| q4 | Dependency order |
| q5 | Recommended answer quality |
| q6 | Stop-loss |
| q7 | Decision record |
| q8 | Batch mode |
| q9 | Recomputing on a change of mind |
| q10 | Habit modules |

## Known gaps

The rubric cannot test long sessions, multi-turn drift, or whether the recommended answers are actually good. Those need a human reading a real transcript.
