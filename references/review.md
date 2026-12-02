# Review: coverage, visuals, accuracy, and understanding

Check the raw source, chapter plan, and actual written notes side by side. Record findings in the project or section log (e.g., a small table: `concept & source`, `note location`, `what failed`, `fix`, `proof it's fixed`). Keep four questions separate even when you check them in one pass: **source coverage**, **visual completeness**, **can a first-timer learn it from this alone?**, and **technical accuracy**.

## 1. Check source coverage and visuals

Account for every page in the assigned source scope, including figure labels, tables, and appendix or late slides. Challenge your own chapter plan: merging slides, skipping a figure, or marking an item `checked` earlier can hide a missed idea. Whenever a slide is marked `merged into §Y`, open `§Y` and verify every distinct relationship from that slide actually survives there. Reviewing each chapter thoroughly avoids having to re-read the whole book at the end.

Check visuals page by page across the source and your draft:
- **Never describe an omitted source figure instead of including it.** If a source graph or diagram is essential, include a clean crop or a faithful clearer redraw.
- **Add a figure when prose struggles.** If a section uses a wall of text to describe a process, geometry, architecture, state transition, or multi-curve comparison, add a clear diagram or plot paired with explanatory prose.
- **Keep large visual audits sharp.** On long slide decks or books where delegation is authorized, audit bounded page ranges in clean independent review passes so context stays focused.

## 2. Check for thin text

A section fails if any of these appear without a clear reason:
- An equation appears with no explanation of what it *means* or when it applies.
- A derivation skips a real step with "clearly", "it follows that", or "it can be shown".
- Connected reasoning is written as slide-style bullet lists instead of prose.
- A figure gets no real interpretation (axes, units, regions, key points, and takeaway).
- A worked example stops at a number with no interpretation or sanity check.
- A section is only a definition plus a formula—no motivation, no limits, no what-if.
- Text hands off the explanation ("see slides", "as discussed in lecture", "similar to above").
- A core concept has neither a worked example nor a what-if question.

## 3. Test whether a first-timer can learn it alone

Pretend you are a student who knows only the stated prerequisites. Try to answer each **check question** using only the chapter. For every answer, point to the exact paragraph, derivation step, worked example, or figure that made it possible. If you had to supply any fact or leap from your own head, the chapter has a gap—fix it.

Use this scale to diagnose the depth achieved for each course concept:

| Level | What the student can do from the chapter alone |
|---|---|
| 1 · Statement | Locate the fact, rule, or equation. |
| 2 · Meaning | Explain what it means and recognize when it applies. |
| 3 · Reasoning | Reconstruct the mechanism, derivation, or procedure under its stated conditions. |
| 4 · Application | Connect intuition to reasoning in a worked application, including choosing the method and checking assumptions. |
| 5 · Transfer | Solve a new **what-if question** (changed condition, reversed question, boundary case, or trade-off) and justify the answer. |

Aim for **levels 4–5** on course concepts, with **level 5** on core ideas students must generalize. (Minor supporting definitions only need clear meaning and role where first used.)

Do not stop checking just because every topic is present and the math is right. Invent a fresh **what-if question**—change an assumption, double a parameter, reverse inputs and outputs, or force a choice between two methods—and check whether the chapter actually equips the student to reason it out. Report the exact failed question or missing link (e.g., "student cannot explain why $f_c$ halves when $R$ doubles"), never vague notes like "needs more depth." Record brief proof when a section passes.

## 4. Verify every result the student will rely on

Check key derivations, every worked example, every technical figure, every source correction, and any major researched addition. Group repeated routine algebra. State whether each result is exact under stated assumptions, approximate, empirical, or illustrative—right where the student uses it.

- Re-derive critical steps from governing definitions, tracking every substitution and approximation.
- Check domains, signs, units, normalization, initial/boundary conditions, and operating regions. Recompute nontrivial numbers independently, including intermediate values.
- Test limits, invariants, counterexamples, and physical or logical sanity; plug solutions back into the original equation when helpful.
- Cross-check prose, equations, figures, and numerical answers against each other. Correct arithmetic on the wrong topology, sign convention, or diagram is still wrong.

Pick verification evidence that fits the subject: truth tables for finite logic, terminal traces for circuits, thread interleavings for concurrency, loop invariants for algorithms, or normalization checks for probability. For plots, verify data/model, axes, units, parameters, and marked points; for diagrams, verify connections, directions, order, and labels. Pretty formatting never proves technical correctness.

Keep nontrivial derivations, check scripts, or reference citations as proof. Plugging numbers into the writer's final formula does not verify how that formula was derived. For source corrections and researched additions, follow [authoring.md](authoring.md).

## 5. Independent review and repair

When authorized and available, use a bounded independent reviewer for hard pedagogical calls, source corrections, tricky derivations, large visual audits, or disagreements. Give the reviewer the raw source, chapter plan, draft, and audience background without nudging toward a verdict (see [execution.md](execution.md)). Otherwise run a separate source-first pass yourself and verify hard results by an alternate method, noting that it was a self-review.

Fix every failed check and any dependent section it affects, updating the chapter plan if the plan caused the gap. Re-test the check question on the revised text and re-verify changed math and rendered pages. Expand review only when a bug points to a wider pattern. Leave unverified claims explicitly `unresolved` instead of marking an unfinished check as `checked`.
