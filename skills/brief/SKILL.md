---
name: brief
description: Turn a finished interview or a messy conversation into a one-page brief with scope, non-goals, success criteria, and open risks.
license: MIT
disable-model-invocation: true
---

# Brief

Synthesize what is already decided. Do not interview.

If something important is missing, do not ask. Write it under Open questions with a one-line reason.

## Process

1. Read the conversation, and any decision record or files the user points at.
2. Fill the template below. Use the user's own words for anything they said explicitly.
3. Save to `briefs/YYYY-MM-DD-<slug>.md` and report the path.

## Template

```markdown
# Brief: <title>

Date: YYYY-MM-DD
Source: <conversation, decision record, ticket>

## Problem

<the problem, from the user's side, in two sentences>

## Who it is for

<one line. name the person, not a demographic>

## Solution

<what gets built or written, in three sentences at most>

## In scope

- <item>

## Out of scope

- <item>. Why: <one line>.

## Success criteria

- <a check someone can run or observe>

## Risks

- <risk>. If it happens: <what you do>.

## Open questions

- <question>. Why it is still open: <one line>.
```

## Rules

- Out of scope is mandatory. A brief without non-goals has no boundary.
- Success criteria must be observable. "Better UX" is not a criterion.
- Keep it to one page. If it runs longer, the scope is too big, say so at the end.

## Done when

The file exists, every section has content, and no section says "TBD".
