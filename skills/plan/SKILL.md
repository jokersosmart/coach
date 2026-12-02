---
name: plan
description: Break a brief into ordered tasks, each with a checkable done-when and explicit blockers, saved one file per task.
license: MIT
disable-model-invocation: true
---

# Plan

Turn a brief into tasks someone could pick up cold.

## Process

1. Read the brief. If there is no brief, offer to run the `brief` skill first.
2. Cut the work into vertical slices: each task delivers something observable, not "write the backend".
3. Order by dependency. A task may only depend on tasks that come before it.
4. Write one file per task in `tasks/<slug>/`, numbered `01-<name>.md`.
5. Write `tasks/<slug>/README.md` with the order and the blockers as a list.

## Task template

```markdown
# <task title>

Depends on: <task numbers, or none>
Size: S | M | L

## Goal

<what is true after this task that was not true before>

## Done when

- <a check someone can run: command, file, page, test>

## Notes

<traps, files to read first, prior decisions that apply>
```

## Rules

- Every task needs a done-when that someone else can check.
- Maximum five tasks in the first wave. More than that means the brief is too big.
- No task may say "refactor" without naming what gets simpler afterwards.
- A task bigger than one sitting gets split, not estimated.

## Done when

Every task file exists, every done-when is checkable, and the README lists the order.
