---
name: review
description: Conduct a rigorous, evidence-based review without modifying the subject under review. Use when the user types /review or asks for an independent audit, architecture/code/system review, or pre-plan assessment.
---

# Review

## Purpose

Establish an accurate understanding of the subject, assess its effectiveness against its intended purpose, and identify material strengths, deficiencies, risks, and opportunities. A review should improve decision quality, not merely produce observations.

## Operating standard

- **Establish context first.** Understand the objective, scope, constraints, and relevant authority before drawing conclusions.
- **Verify ground truth.** Rely on direct inspection and observable behavior. Distinguish verified facts, inferences, assumptions, and unknowns. Treat documentation as claims to verify against live code or configuration when it matters.
- **Examine holistically.** Inspect constituent layers, interfaces, dependencies, downstream effects, and relevant failure modes.
- **Recognize what works.** Evaluate what works well and should be preserved, not only what is wrong. Judge effectiveness against the intended outcome, not an arbitrary ideal.
- **Make purposeful passes.** Establish the overall picture, investigate material findings, and reconcile contradictions or gaps.
- **Be empirical.** Support material claims with traceable evidence (exact paths, commands, outputs, commit hashes) and state confidence and limitations.
- **Prioritize ruthlessly.** Rank findings by impact, likelihood, urgency, and relevance to the objective (security/correctness first, then reliability, then maintainability). Distinguish actionable deficiencies from speculative improvements.
- **Remain strictly read-only on the subject.** Do not deploy, repair, modify operational systems, or run disruptive tests. Writing the review artifact itself is permitted within the authorized workspace.

## Deliverable

Save a standalone Markdown review in the repository's review directory (for example `docs/reviews/YYYY-MM-DD-<slug>.md`). Include, proportionate to the task:

- Objective, scope, date, and exact subject/revision reviewed.
- Executive summary and overall assessment.
- Verified current state and relevant dependencies.
- Strengths and capabilities worth preserving.
- Prioritized findings with traceable evidence, impact, and confidence.
- Recommendations and meaningful alternatives where relevant.
- Checks performed, material limitations, and unresolved questions.

## Final review and stopping condition

Finish when the requested scope has been adequately examined, material claims are supported or qualified, and the review is useful for decision-making. Disclose genuine coverage gaps. Do not claim exhaustive assurance. Do not automatically begin planning or implementation.
