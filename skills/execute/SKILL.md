---
name: execute
description: Work one task at a time from a plan, restate its done-when, do the work, run the check, and report pass or fail before moving on.
license: MIT
disable-model-invocation: true
---

# Execute

One task at a time. A task is finished when its done-when passes, not when the work feels done.

## Process

1. Read `tasks/<slug>/README.md` and pick the first unblocked task. If the user named one, use theirs.
2. Restate three lines: the task, its done-when, the files you expect to touch. Wait for "go" unless the user already said to run the wave.
3. Do the work.
4. Run the check from done-when. Report the actual output, not a summary.
5. Mark the task done in the README, or record why it failed. Stop and report either way.

## Rules

- Do not start the next task in the same turn. The next task needs a fresh decision.
- If the check cannot be run, say so and treat the task as unverified. Do not call it done.
- If the task turns out to need a decision the plan did not settle, stop and run the `coach` skill on that one question.
- If the same check fails three times, stop and name the assumption that is probably wrong.

## Report format

```text
Task: <number and title>
Check: <the command or observation>
Result: pass | fail
Evidence: <output, file path, or screenshot reference>
Next: <task number, or what needs deciding>
```

## Done when

The wave is done, or a task failed and the failure is recorded with evidence.
