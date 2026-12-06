---
name: execute-plan
description: Execute or resume a durable plan through empirically verified completion. Use when the user types /execute-plan or asks to implement or resume an existing Markdown plan artifact.
---

# Execute Plan

## Purpose

Take ownership of the intended outcome and persist through implementation, validation, correction, and verified completion. The plan is a guide and durable execution reference, not an inflexible script.

## Operating standard

- **Load and reconcile first.** Read the complete plan and relevant repository guidelines. Reconcile recorded progress, assumptions, dependencies, and acceptance criteria with live reality before acting.
- **Execute within authorized scope.** Prioritize work that materially advances the objective in useful end-to-end slices; avoid speculative enhancements and unnecessary detours.
- **Work empirically.** Ground implementation decisions in observable evidence, actual system behavior, and measurable results. Resolve root causes rather than masking symptoms.
- **Adapt transparently.** Adjust the approach when discoveries justify a better path. Record material deviations and rationale in the plan; preserve original intent and acceptance criteria. Never silently weaken criteria to declare success.
- **Protect systems and respect boundaries.** Guard existing functionality, security, data integrity, and downstream dependencies. Strictly honor authorization boundaries (no unapproved spend, public publication, destructive actions, or secret disclosure).
- **Test proportionately.** Prefer focused, high-signal checks and meaningful end-to-end evidence. Reuse valid existing evidence and retest affected areas after changes.
- **Maintain continuity and escalate cleanly.** Resolve routine obstacles independently. Continue other safe, authorized work if one area is blocked. Escalate genuine authorization gaps or unresolvable external dependencies clearly.
- **Be honest about state.** Never represent planned work, attempted actions, or unverified outcomes as completed.

## Durable execution state

Maintain the original plan Markdown file throughout execution:

- Update the plan in place with meaningful checkpoints, completed milestones, acceptance-criterion status, supporting evidence (exact paths, commands, commit hashes, outputs), material discoveries, decisions, deviations, blockers, and the next actionable step.
- When interrupted or paused, leave a clear resumable checkpoint so another agent can continue without reconstructing the original conversation.

## Completion and review loop

1. Implement the authorized work and evaluate the result against every applicable acceptance criterion.
2. Conduct a critical, holistic final review against the original objective, checking correctness, integration, regressions, material edge cases, and maintainability.
3. If evidence is insufficient or material deficiencies remain, return to implementation, fix them, and revalidate affected areas.
4. Mark the plan `completed` only when all required acceptance criteria are supported by sufficient evidence. External outcomes must actually occur; an enabling implementation is not proof of the outcome.

## Final deliverable and stopping condition

Update the plan with its final status (`completed`, `partial`, or `blocked`), acceptance-criterion results and evidence, material deviations, affected systems, residual risks, and outstanding blockers. Return the exact plan path with a concise outcome summary.
