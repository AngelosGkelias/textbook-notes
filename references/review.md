# Teaching and technical review

Compare the raw source, teaching specification, and actual chapter and figures. Record evidence in the existing section or project log (for example, a compact findings table with concept/source, output anchor, failed criterion or check, local repair, and closure evidence). Keep source-coverage, technical-accuracy, and teachability outcomes distinct even when one pass checks all three.

## Source-to-output and visual audit

Account for the complete assigned source scope, including graphical annotations, tables, and late or appendix material. Challenge the specification itself: consolidation, omitted visuals, and prior accepted status can conceal a missed objective. When a relationship is marked redundant, inspect the claimed alternative destination to verify the relationship actually survives there. Section reviews can collectively supply the full audit without rereading the entire book at integration.

Perform a **page-by-page visual check** across the assigned source and draft:
- **Never substitute prose for an essential figure.** Describing a source figure in text instead of including it (or a faithful clearer replacement) does not satisfy a visual requirement.
- **Upgrade text-heavy explanations where a visual teaches better.** If a section struggles to describe a process, geometry, architecture, state transition, or comparison purely in prose, add an appropriate diagram or plot paired with concise explanatory text.
- **Keep review context focused on large sources.** When auditing long decks or books and delegation is authorized, batch bounded page ranges into clean independent review passes rather than accumulating stale context across dozens of pages.

## Test teachability

Read as a first-time learner who has only the declared audience prerequisites. Attempt the specification's understanding actions using only the chapter. Cite the explanation, intermediate steps, worked application, or interpreted figure that enables each answer—any subject knowledge or leap you have to supply mentally exposes a teaching gap.

Use this diagnostic scale to judge the highest depth supported by the chapter for each substantive concept or coherent group:

| Level | What the student can learn to do |
|---|---|
| 1 · Statement | Locate the fact, rule, or equation. |
| 2 · Meaning | Explain what the statement means and recognize where it applies. |
| 3 · Reasoning | Reconstruct the causal mechanism, derivation, or procedure under its stated conditions. |
| 4 · Application | Connect intuition to reasoning in an interpreted application, including method choice and assumptions. |
| 5 · Transfer | Reason through an unfamiliar case, changed assumption, boundary, or trade-off and justify the result. |

Aim for **levels 4–5** on substantive material, with **level 5** for central ideas students must generalize. (Simple supporting definitions only need clear meaning and role at their point of use.)

Challenge acceptance even when coverage is complete, derivations are valid, and worked examples compute the right number. Add a transfer probe that changes a meaningful condition, reverses the question, or requires choosing between plausible methods. Look for missing causal links, hidden prerequisites, unexplained choices in derivations, figures the student cannot interpret, or examples that teach mechanical substitution without interpretation. Report the concrete failed action or missing inference—never vague feedback like “needs more depth.” Preserve representative evidence when a section passes.

## Verify consequential results

Verify important derivations, every worked example and technical figure, source corrections, and consequential supplemental claims. Group repeated routine identities. State whether a claim is exact under stated assumptions, approximate, empirical, or illustrative, and make those conditions visible where the student uses the result.

- Reconstruct critical steps from governing definitions and equations, noting every intermediate substitution and approximation.
- Check domains, signs, units, normalization, initial/boundary conditions, and operating regions. Recompute nontrivial numerical results independently, including displayed intermediate values.
- Test limits, invariants, counterexamples, and physical or logical plausibility; substitute solutions back into governing relations where helpful.
- Cross-check prose, equations, figures, and results for agreement. A correct calculation built on the wrong topology, sign convention, or figure is still wrong.

Choose subject-specific evidence rather than a generic checklist: truth tables for finite logic, node/terminal traces for circuits, interleavings for concurrency, loop invariants for algorithms, or normalization/conditioning checks for probability. For plots, verify data/model, axes, units, parameters, and representative points; for diagrams, verify connections, directions, state/event order, and labels. Graphic polish is separate from semantic correctness.

Retain nontrivial derivations, scripts, traces, or reference passages as evidence. Use symbolic tools or simulation only when they add confidence and their assumptions match the problem; plugging numbers into the writer's final formula does not verify its derivation. For source corrections and researched additions, follow [authoring.md](authoring.md).

## Independence and repair

When authorized and available, use a bounded independent reviewer for difficult teaching judgments, consequential corrections, complex derivations, visual page audits on large sources, or unresolved disagreement. Supply raw evidence and audience assumptions without steering toward a verdict; see [execution.md](execution.md). Otherwise conduct a separate source-first review and an alternate-method check or re-derivation for hard results, disclosing self-review.

Repair the failed criterion and affected dependents, updating the specification if it caused the gap. Re-run the probe on the revised text and recheck affected calculations and rendered pages. Broaden review only when a finding reveals a systemic issue or changed dependency. Leave unsupported results explicitly unresolved rather than marking an unfinished check as passed.
