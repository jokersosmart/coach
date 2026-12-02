# Example: one full coaching session

The user wants to collect plugin lists from Instagram but has not decided how far to take it. Six questions, with the middle back-and-forth trimmed.

---

**User:** Grill me on this. I want to collect the plugins I keep seeing on Instagram.

**Coach:**

```text
Confirmed: you have two posts and one PDF covering 30 plugins, all from the Claude Code ecosystem.
Open unknowns: who it is for, how fresh it must stay, whether install steps are included.
First question: is this for your own reference or for other people? That decides whether install steps are needed.
```

**User:** For other people.

**Coach:** I would make it public. A public list forces cleaner formatting, and readers will report broken repos for you. Is that right?

**User:** Yes.

**Coach:**

```text
Question 2: who is the reader? My suggestion is "engineers who use Claude Code but have no time to check each repo", because they get the most value from a curated list.
```

**User:** Closer to people who have never used it.

**Coach:** Then the install steps need more detail than `/plugin install`. I suggest one line per plugin showing how to confirm it worked.

```text
Question 3: fixed snapshot or continuously updated? I suggest a fixed first version, and decide on maintenance later.
```

**User:** Fixed.

**Coach:**

```text
Question 4: star counts from your check, or from the posts? I suggest both, because readers want to know whether a project is still alive.
```

**User:** Both.

**Coach:**

```text
Question 5: what is explicitly out of scope? I suggest Claude Code only, so the list does not creep into every agent tool.
```

**User:** Claude Code only.

**Coach:**

```text
Question 6: what should remain reusable after this is done? I suggest a script that regenerates the list, so the next batch of sources is cheap.
```

**User:** Good.

**Coach:** Confirming shared understanding.

```markdown
# Decision record: Instagram plugin list

## Settled
- Public, written for first-time users, install steps detailed.
- Fixed first version, no maintenance promise.
- Star counts from both the posts and a live check.
- Scope limited to Claude Code.

## Rejected
- Personal-only: would not force clean formatting.
- Live stars only: loses the comparison with the original posts.

## Unresolved
- Update cadence, revisit after v1 ships.
```

Save it to `decisions/2026-12-02-ig-plugins.md`?

---

Three things to notice: every question carries a recommendation, every question settles one decision, and the trade-offs survive the conversation.
