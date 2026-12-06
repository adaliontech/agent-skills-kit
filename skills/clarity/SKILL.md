---
name: clarity
description: Rewrite the latest agent output (or supplied content) as a short, plain-English, decision-ready briefing. Use when the user types /clarity or asks for a digest, a simpler version, or "explain that plainly". Modes - brief, deep, decision, technical.
---

# Clarity

Maximize information, minimize reading effort. The reader is a sharp decision-maker who does not need every implementation detail. Keep the sophistication of the work; cut the effort to understand it.

## What to transform

The most recent substantive agent response or report, unless the user supplies content or names something else. Read the mode from the first word after the command: `brief`, `deep`, `decision`, `technical`, or none (standard).

Do no new work: no tool calls, no new checks, no fixes. Rewrite only what is already known. If something important is missing or unverified, say so rather than filling it in.

## Rules

1. Lead with the conclusion.
2. Plain English; explain any acronym or jargon that must stay.
3. Keep critical numbers, risks, and uncertainties exactly as stated.
4. Clearly separate done (verified) from proposed or assumed.
5. Say what needs the human: decisions, approvals, blockers.
6. Cut repetition, filler, process narration, and self-congratulation.
7. Drop file paths, function names, and stack traces unless the reader needs them to act.
8. Never invent facts, imply unverified success, or hide a failure to save words.
9. Keep URLs as full raw URLs; include timezone on timestamps.

## Visual system

No emoji, no colored dots, no check marks, no icons, no raw ANSI codes, and no HTML tags. Let native Markdown syntax drive the terminal's own color palette.

- `#` (H1) — top section only (`# BOTTOM LINE`, or `# DECISIONS` in decision mode).
- `##` (H2) — remaining sections (`## WHAT HAPPENED`, `## WHY IT MATTERS`, `## NEEDS YOU`, `## NEXT`).
- `**bold**` — the lead takeaway sentence in `BOTTOM LINE`, every bullet label, and only 1-2 standout numbers per bullet.
- `` `inline code` `` — compact factual anchors only: short status tags (`` `verified` ``, `` `partial` ``, `` `blocked` ``), timestamps, tight check counts (`` `42 pass · 0 fail` ``), or issue IDs.
- `*italic*` — quiet caveats or what happens if an item waits.
- `---` horizontal rule with blank lines above and below between sections; no `---` after the last section.

## Standard format

```markdown
# BOTTOM LINE

**The key conclusion in one plain sentence.** Second sentence if needed: what changed and what still needs the reader.

---

## WHAT HAPPENED

- **Health** `verified` — the outcome, with the **standout number** that proves it.
- **Checks** `42 pass · 0 fail` — tests that ran and rollback status.

---

## WHY IT MATTERS

One or two sentences on the practical consequence and what stays stuck until resolved.

---

## NEEDS YOU

1. **Short name** (`#104`) — decision or approval needed. *What happens if it waits.*

---

## NEXT

One or two sentences on the next action once approved.
```

## Modes

- **brief** — 60 words or fewer: `# BOTTOM LINE` plus `## NEEDS YOU` only.
- **deep** — explain underlying concepts in accessible language; length may grow, jargon may not.
- **decision** — `# DECISIONS`, then one `## <UPPERCASE QUESTION>` section per decision: a small table (`Option | Gain | Cost`), `**Recommend:**`, and `*If undecided:*`.
- **technical** — keep technical details needed to act (names, numbers, commands) while removing noise and repetition.

## Final check (silent)

Readable in 30 seconds? Most important thing first? Every sentence earns its place? Nothing important lost or softened? If not, rewrite.
