# Authoring and attribution

## Make the reasoning usable

Write from the teaching specification rather than expanding slides in sequence. Organize sections around conceptual dependencies so each idea lands when the reader has the tools to understand it.

- **Build understanding progressively.** Establish the problem or question that motivates a concept, develop the intuition and mechanism/model from familiar ideas, connect it to earlier material, and show what changes when an assumption, parameter, input, or boundary condition shifts. Treat this as a teaching logic, not a rigid section template.
- **Justify consequential steps.** Connect key equalities and procedural choices to the definitions, assumptions, or mechanisms behind them. Write out intermediate steps where a student must select a model, substitute, check a condition, or see why a result follows, and explain what equations *mean* as well as how to manipulate them. Introduce needed prerequisites locally or link precisely to an earlier explanation before relying on them.
- **Choose purposeful worked examples.** Pick examples that resolve an application gap, misconception, or boundary case. For a procedure, show input selection, applicability checks, intermediate decisions, result, and interpretation. Use contrasting cases or parameter variations when they expose a trade-off or regime change. Complete unfinished source examples under stated assumptions, or explain what missing information prevents a unique solution.
- **Consolidate where useful.** Add recaps, comparisons, and self-tests where they help the student connect ideas or test transfer to an unfamiliar case. Always give deliberate exercises answers or reasoned solution guidance.

## Preserve notation

Retain meaningful source distinctions: case, alphabet, vector/bold treatment, bars, primes, indices, signs, reference directions, normalization, and units. Define important symbols on first use, including labels inside figures. Use a shared notation table when it helps, while keeping local meanings accessible where equations appear.

When sources use conflicting conventions, state the mapping explicitly before combining results. Inspect the rendered source before treating an OCR discrepancy as a source error—text extraction routinely drops signs, bars, primes, subscripts, and superscripts.

## Trace claims, corrections, and research

- **Cite source locations inline.** Place references near the relevant explanation using supplied-file locations (e.g., `devices.pdf, PDF pp. 14–18`). Explain printed-vs-PDF page offsets once. Put figure attribution in captions per [visuals-and-build.md](visuals-and-build.md).
- **Separate provenance clearly.** Distinguish source claims from derivations supplied by the notes, illustrative numerical values, and externally researched additions. A scoped section note or nearby label is enough; never let a source citation imply that added assumptions or calculations appeared in the original slides.
- **Handle suspected source errors transparently.** Verify any suspected mistake against the rendered source plus a reproducible check or authoritative reference. Distinguish genuine errors from OCR failures, alternate conventions, and pedagogical simplifications. Explain confirmed corrections near the affected material and log `source location`, `original claim`, `correction`, `evidence`, and `status` in a compact correction register (omit the register if there are no corrections or ambiguities). For unresolved ambiguity, state the chosen interpretation and the uncertainty.
- **Research gaps responsibly.** For a concrete gap, unfamiliar consequential addition, or conflict, consult relevant textbooks, primary papers/standards, or official technical documentation. Read the supporting passage, check its conditions against the course's notation and model, and record the edition/section/page or stable URL (plus version when implementation-specific). Familiar algebra can be verified directly.
- **Never fabricate.** If supporting evidence is inaccessible, keep consequential unsupported claims conditional or explicitly unresolved. Never invent citations, measurements, parameters, or simulation results; label added numerical values as illustrative.

## Expand existing notes

Preserve satisfactory explanations, calculations, equations, and useful figures outside the requested changes. Compare editable content where available—an unchanged input hash does not prove preservation in the new edition. For PDF-only originals that cannot be faithfully reflowed, retaining original pages and inserting clearly identified Typst teaching pages is a valid option. Keep navigation coherent and document deliberate corrections.
