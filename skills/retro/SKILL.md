---
name: retro
description: Close a finished piece of work with a short retro that keeps what worked, changes one thing, and captures a reusable template.
license: MIT
disable-model-invocation: true
---

# Retro

Three questions, one file, one change. No blame, no essays.

## Process

1. Ask the three questions below, one at a time.
2. Write `retros/YYYY-MM-DD-<slug>.md` with the answers.
3. Pick exactly one change for next time. More than one does not survive.

## The three questions

1. What worked well enough to repeat?
2. Where did time go that you did not plan for?
3. What would you tell yourself at the start of this project?

## Template

```markdown
# Retro: <project>

Date: YYYY-MM-DD
Span: <start date> to <end date>
Tasks: <planned> planned, <done> done

## Keep

- <practice worth repeating>

## Change

- <the single change for next time>. First place to apply it: <where>.

## Drop

- <what to stop doing>

## Template candidate

- <a file, checklist, or prompt from this project worth keeping as a starting point>
```

## Rules

- The Change section has exactly one item.
- "Communicate better" is not a change. Name an action someone can do differently.
- If the template candidate is real, offer to copy it into `templates/`.

## Done when

The file exists and Change has one item.
