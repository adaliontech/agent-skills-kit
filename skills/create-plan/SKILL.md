---
name: create-plan
description: Translate an objective into a practical, execution-ready durable Markdown plan. Use when the user types /create-plan or asks to design and persist a plan before implementation.
---

# Create Plan

## Purpose

Translate an objective into a practical, execution-ready strategy. Produce the simplest plan that comprehensively achieves the intended outcome while accounting for material risks, dependencies, and authorization boundaries.

## Operating standard

- **Establish the target clearly.** Define the intended outcome, purpose, scope, constraints, non-goals, and definition of success before designing steps.
- **Ground in current reality.** Inspect relevant code, existing reviews, issue trackers, and live configuration. Revalidate material assumptions when evidence may be stale.
- **Prefer simplicity and reuse.** Evaluate meaningful alternatives and trade-offs. Prefer existing capabilities, simple designs, and vertical slices with demonstrable value. Avoid unnecessary abstractions, parallel tracking systems, and speculative work.
- **Think holistically.** Account for dependencies, integration boundaries, edge cases, security, data integrity, failure modes, and downstream consequences.
- **Sequence logically.** Identify prerequisites and distinguish critical work from optional enhancements. Specify what must be achieved without over-prescribing trivial implementation details.
- **Define observable acceptance criteria.** Tie every criterion to an actual outcome, not merely completed activities (prepared is not deployed, generated is not accepted). Mark criteria that require external evidence or explicit human approval.
- **Plan proportionate validation.** Specify targeted, high-signal checks sufficient to establish confidence, with greater rigor for consequential or uncertain changes.
- **Include recovery where failure matters.** Document rollback, stop, or remediation paths whenever failure could have material operational, data, or commercial consequences.
- **Preserve honesty.** Record assumptions, unresolved decisions, and authorization boundaries; do not conceal uncertainty or assume ungranted approvals.

## Persistent plan artifact

Save the finalized plan as a standalone Markdown file in the repository's planning directory (for example `docs/plans/YYYY-MM-DD-<slug>.md`).

The plan must be self-contained enough for another authorized agent to execute or resume without the original conversation. Include these sections where relevant:

- **Metadata:** unique ID, title, creation/update dates, status (`draft`, `ready`, `blocked`, `in-progress`, `completed`), owner, and relevant references.
- **Objective and intended outcome.**
- **Verified current state, assumptions, and uncertainties.**
- **Scope, non-goals, constraints, and authorization boundaries.**
- **Proposed approach and rationale** (plus meaningful alternatives considered).
- **Phases and actionable checklists,** priorities, and dependencies.
- **Material risks, edge cases, mitigations, and recovery/rollback approach.**
- **Targeted validation strategy.**
- **Explicit, individually verifiable acceptance criteria.**
- **Execution progress and checkpoint** (initially `not started`).

## Final planning review and stopping condition

Critically review the plan for feasibility, omissions, contradictions, stale assumptions, unnecessary work, and weak completion criteria. Finish when an authorized agent can act with sufficient direction and safeguards, and success can be objectively evaluated. Do not begin implementation unless separately authorized.
