# Structural gate: validate what is actually registered and tested

Baseline: a243d0162e4747160f088af7808770e3a5fac053.

## Decision
- Evidence (#19): the previous CLI announced success on valid 7-skill/10-case input, but substring checks could mistake comments or wrong names for frontmatter fields, and registration presence did not mean every skill was registered.
- Verification (#29): validate bounded frontmatter, nonempty descriptions and skill bodies, canonical local registry and marketplace entry, strict JSON objects, nonempty evals, typed unique IDs and lists. Reject duplicate JSON keys. Diagnostics fail the CLI with exit 1 instead of relying on an exception traceback.
- Constraints (#31): no new dependency or general-purpose YAML claims. Support this project's flat frontmatter and indented description block scalars. Do not modify skill instructions, install a plugin, run an actual model, change marketplace visibility, or claim eval performance.
- Comparison (#42): run the actual CLI in disposable copies, with unchanged input checksums. Baseline CLI control passed; new unittest suite on baseline fails (41 failure reports, including subtests). On candidate: 7 skills/10 cases pass and all 10 unittest methods pass, covering positive controls and invalid-package cases. Source inputs remain unchanged.

## Reproduce
- python3 scripts/check.py
- python3 -m unittest discover -s tests

CI runs both commands. This validates the package artifacts and eval schema, not whether an agent satisfies every expectation or avoids failures in a real session.

## Independent acceptance

Separate from the implementation tests, the same 32 fresh package fixtures were executed through the original and candidate CLI, with correct exit handling, no traceback for a rejected fixture, and all fixture bytes hashed before and after each invocation. The old checker satisfied 6/32; the new checker satisfies 32/32. Five valid controls (current package, CRLF, registry order, case order, folded description) succeed in both. One invalid duplicate-ID control was already rejected correctly; the other 26 invalid cases either passed or returned an unhandled exception before. The 10 unittest methods passed again in an independent checkout. The 21 original UTF-8 Git blobs were pinned; the patch rejects a second application and reverses to all 21 exact source blobs. The existing PNG is not part of the text-only replay and remains untouched. These checks are structural, not live Claude/Codex or model-behavior evaluations.
