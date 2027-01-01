# coach

Turn a fuzzy idea into finished work in five steps: interview, brief, plan, execute, retro.

Seven agent skills, English, MIT. Built for Claude Code and any tool that supports Agent Skills. Fork it, edit it, hand it to someone else.

## The flow

![The coach workflow](images/workflow.png)

| Step | Skill | What it does | Leaves behind |
| --- | --- | --- | --- |
| 1 | `coach` | Interviews you one question at a time until the idea is sharp | A decision record |
| 1b | `coach-docs` | Same interview, writes the glossary and ADRs as it goes | `CONTEXT.md`, ADRs |
| 2 | `brief` | Collapses the conversation into one page, no new questions | `briefs/<date>-<slug>.md` |
| 3 | `plan` | Cuts the brief into ordered tasks with checkable done-when | `tasks/<slug>/` |
| 4 | `execute` | One task at a time, runs the check, reports pass or fail | Task status |
| 5 | `retro` | Three questions, one change, one reusable template | `retros/` |
| any | `ask-coach` | Routes you to the right skill | One command |

## Install

```bash
# As a plugin
/plugin marketplace add jokersosmart/coach
/plugin install coach@coach

# Or copy every skill
git clone https://github.com/jokersosmart/coach.git
cp -r coach/skills/* ~/.claude/skills/
```

## Start here

```text
/coach I want to build a small tool that collects plugin lists from Instagram. Grill me first.
```

When the interview closes, continue with:

```text
/brief
/plan
/execute
/retro
```

Not sure which one you need?

```text
/ask-coach I have a pile of notes and no decision yet
```

## The six rules inside coach

1. One question at a time
2. A recommended answer on every question
3. Dependency order
4. Facts looked up, decisions handed back
5. No action before shared understanding
6. No cap on questions

Every other skill inherits the spirit: one thing at a time, check before claiming done, leave a file behind.

## Why it is shaped this way

- **Separate entry points from primitives.** `brief`, `plan`, `execute`, and `retro` are things you invoke. `coach` can be reached by the model on its own.
- **One output per skill.** A decision record, a brief, a task file, a check result, a retro. Five artifacts, each readable on its own.
- **State lives in files.** Conversations end, files do not.
- **Done is checkable.** Every task carries a done-when someone else can run.

## Repo tour

| Path | What it is |
| --- | --- |
| `skills/coach/SKILL.md` | The interview skill, the heart of the flow |
| `skills/coach-docs/SKILL.md` | Interview plus glossary and ADR writing |
| `skills/brief/SKILL.md` | Conversation to one page |
| `skills/plan/SKILL.md` | Brief to ordered tasks |
| `skills/execute/SKILL.md` | One task, one check, one report |
| `skills/retro/SKILL.md` | Three questions, one change |
| `skills/ask-coach/SKILL.md` | Router |
| `.claude-plugin/` | Plugin and marketplace manifests |
| `docs/patterns.md` | Six places the flow pays off |
| `docs/design-notes.md` | What each rule buys and costs |
| `examples/` | A full session and the decision record template |
| `evals/` | Ten cases and a rubric for the interview |
| `scripts/check.py` | Validates every skill, the manifest, and the eval file |
| `CHANGELOG.md` | What changed and when |

## Make it yours

The usual edits: rename the skills, change where artifacts are written, adjust the stop-loss thresholds. Everything lives in plain Markdown, so a text editor is enough.

To add a skill, copy the closest one, change the frontmatter, and add the path to `.claude-plugin/plugin.json`. `python3 scripts/check.py` will tell you if you missed something.


### Validation

Run `python3 scripts/check.py` and `python3 -m unittest discover -s tests` before publishing.
The structural gate requires matching skill names and directories, a nonempty description/body,
an exact local plugin registry, a matching local marketplace entry, and nonempty JSONL eval
cases with unique string IDs and nonempty string-list expectations/failures.
Frontmatter supports the repository's flat key/value dialect, quoted strings, and indented
folded or literal descriptions; it is not a general-purpose YAML validator.
The check reads files only. Passing it does not establish that an agent performs the behaviours
in the eval rubric; run those separately in fresh sessions.


## Writing style

The docs follow the answer-first style of [panda850819/i-have-adhd-zh-tw](https://github.com/panda850819/i-have-adhd-zh-tw): answer in the first line, no warm-up sentences, lists grouped, no repeated summary at the end.

## License

MIT. Design inspired by Matt Pocock's [skills](https://github.com/mattpocock/skills); all text rewritten.
