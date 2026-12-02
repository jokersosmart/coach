# coach

One question at a time, until a fuzzy idea is sharp enough to build.

An agent skill in English, for Claude Code or any tool that supports Agent Skills. MIT licensed. Fork it, edit it, hand it to someone else.

## Install

```bash
# Personal, available in every project
git clone https://github.com/jokersosmart/coach.git ~/.claude/skills/coach

# Per project, versioned with your code
git clone https://github.com/jokersosmart/coach.git .claude/skills/coach

# No install: paste the full SKILL.md into the chat
```

Open a new session and type `/coach`, or just say "grill me on this plan".

## Usage

```text
/coach I want to build a small tool that collects plugin lists from Instagram, but the scope is still unclear.
```

It opens with three lines: confirmed facts, the three open unknowns, and the first question. Then one question at a time, each with a recommended answer. You answer, it follows up, until you confirm shared understanding.

Say "ask them all at once" to switch to batched rounds.

## What it does

- Asks one question at a time and waits.
- Attaches a recommended answer and one line of reasoning to every question.
- Looks up facts itself and leaves decisions to you.
- Refuses to start building before you confirm.
- Closes with a decision record: settled, rejected, unresolved.

## What it does not do

- It does not start coding or writing files mid-interview.
- It does not ask for anything a file can answer.
- It does not bounce decisions back as "what do you think".

## Where it fits

| Situation | Example |
| --- | --- |
| Product and features | How far should this tool go |
| Writing | Who is this for, and what is the argument |
| Learning | Where to start, and how to know it worked |
| Career and life | Whether to take the job or the client |
| Process design | Whether a recurring chore is worth automating |

## The six rules

1. One question at a time
2. A recommended answer on every question
3. Dependency order
4. Facts looked up, decisions handed back
5. No action before shared understanding
6. No cap on questions

Where the rules come from, and what each one costs, is in [docs/design-notes.md](docs/design-notes.md).

## Thinking-habit modules

When the interview stalls, it picks one of six modules: right problem, constraints, decision tree plus utility, bias check, testability, audience. The exact wording is in SKILL.md.

## Writing style

This repo follows the answer-first style of [panda850819/i-have-adhd-zh-tw](https://github.com/panda850819/i-have-adhd-zh-tw): answer in the first line, no warm-up sentences, long lists grouped, no repeated summary at the end.

That skill covers Traditional Chinese output. For shorter, faster answers in Chinese, install it alongside coach:

```bash
npx skills add panda850819/i-have-adhd-zh-tw
```

## Repo tour

| Path | What it is |
| --- | --- |
| `SKILL.md` | The skill itself. This is the only file you need to install. |
| `docs/patterns.md` | Six places it pays off, with the opening line for each |
| `docs/design-notes.md` | What each rule buys and costs, the four slots you can swap |
| `examples/session-example.md` | A full six-question session |
| `examples/decision-record-template.md` | The output format, with three rules for filling it in |
| `evals/cases.jsonl` | Ten test cases, each with expected and forbidden behaviour |
| `evals/rubric.md` | How to score them |
| `scripts/check.py` | Validates the frontmatter, the eval file, and empty docs |
| `CHANGELOG.md` | What changed and when |

## How it grows

coach stays one primitive on purpose. When it needs a new behaviour, the usual move is a new file, not a longer SKILL.md.

- A new way of asking goes into the habit modules table.
- A new ending goes into `examples/` as a template.
- A new failure mode goes into `evals/cases.jsonl` first, then into the rules.
- A whole new workflow becomes a separate skill that calls this one, the way `grill-with-docs` calls `grilling`.

## Layout

```
coach/
├── SKILL.md                 # the skill itself
├── README.md                # this file
├── examples/session-example.md
├── docs/patterns.md         # six usage patterns
├── docs/design-notes.md     # rules, slots, trade-offs
├── evals/                   # ten cases and a rubric
├── scripts/check.py         # CI validation
└── LICENSE                  # MIT
```

## Make it yours

Copy the folder and edit three things: the name, the decision-record path, and the stop-loss thresholds.

## License

MIT. Design inspired by Matt Pocock's [grilling](https://github.com/mattpocock/skills); all text rewritten.
