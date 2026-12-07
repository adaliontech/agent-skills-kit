# agent-skills-kit

Portable, harness-agnostic **agent skills** (`SKILL.md`) and a zero-dependency schema/lint validator for multi-agent engineering workflows (Claude Code, Codex CLI, Antigravity, Cursor, and other `SKILL.md`-compatible harnesses).

## Included Skills

| Skill | Trigger | Purpose |
| --- | --- | --- |
| `create-plan` | `/create-plan` | Translate an objective into a durable, execution-ready Markdown plan with explicit acceptance criteria and rollback paths. |
| `execute-plan` | `/execute-plan` | Execute or resume a durable Markdown plan through empirically verified completion with in-place checkpoints. |
| `review` | `/review` | Conduct a rigorous, read-only, evidence-based audit of code, architecture, or systems without modifying the subject. |
| `clarity` | `/clarity` | Rewrite dense agent output into a short, plain-English, decision-ready briefing (`brief`, `deep`, `decision`, `technical`). |

## Quick Start

Copy or symlink the skills into your harness skills directory (for example `~/.agents/skills/`):

```bash
mkdir -p ~/.agents/skills
for skill in skills/*; do
  ln -sfn "$(pwd)/$skill" "$HOME/.agents/skills/$(basename "$skill")"
done
```

## Validation & Tests

Run the built-in schema and lint validator:

```bash
python3 scripts/validate_skills.py
```

Run the test suite:

```bash
python3 -m unittest discover -s tests -v
```

## Maintainer

Maintained by [Adalion (Simba Pool)](https://simbapool.com) as part of our open multi-agent engineering and Cardano research tooling.

## License

MIT — see [LICENSE](LICENSE).
