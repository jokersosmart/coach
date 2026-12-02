---
name: coach-docs
description: Run the coach interview and write the vocabulary and hard decisions down as you go, so the alignment survives the session.
license: MIT
disable-model-invocation: true
---

# Coach with docs

Run the `coach` skill, with one addition: write things down the moment they settle.

## What gets written

| Artifact | When | Where |
| --- | --- | --- |
| Glossary term | The moment a fuzzy word becomes precise | `CONTEXT.md` |
| Architecture or product decision | Only when all three conditions below hold | `docs/adr/NNNN-<slug>.md` |
| Decision record | At the end of the interview | `decisions/YYYY-MM-DD-<topic>.md` |

## When a decision earns an ADR

All three must be true:

1. Hard to reverse.
2. Surprising without the context.
3. The result of a real trade-off.

Most sessions produce a sharper glossary and zero ADRs. That is the expected shape.

## Glossary rules

- One term per line: the term, then a one-sentence definition in the project's own words.
- Record what the term is not, when it is easily confused with a neighbour.
- No implementation details, no specs. The glossary is vocabulary only.

## ADR template

```markdown
# <decision>

Status: accepted
Date: YYYY-MM-DD

## Context

<what forced a decision>

## Decision

<what was chosen>

## Alternatives

- <option>. Rejected because: <one line>.

## Consequences

<what gets easier, what gets harder>
```

## Done when

The interview is closed, the glossary reflects every term that was sharpened, and every ADR passes the three-condition test.
