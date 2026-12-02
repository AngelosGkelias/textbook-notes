# Writing explanations, notation, and citations

Write for a student learning the subject for the first time with no lecturer in the room. See [exemplar.md](exemplar.md) for a side-by-side example of thin prose versus a full textbook explanation.

## Write one section at a time

Keep one `.typ` file per chapter by default (e.g., `chapters/01-topic.typ`), splitting only unusually long chapters if needed. Write or append **one section (one concept group)** per file write or edit—never draft an entire multi-section chapter in a single response, because cramming a whole chapter into one turn compresses explanations into summaries. After writing each section, check it against the thin-text checklist in [review.md](review.md) before moving to the next section.

## Make the reasoning teach

Write from your chapter plan rather than walking through slides one by one. Order sections by what the student needs first.

- **Use connected prose, not slide bullets.** Explain linked ideas in clear paragraphs. Save bullet lists for genuinely list-like items (such as assumptions, properties, or algorithm steps).
- **Follow a natural teaching arc.** Start with the problem or question that makes the concept necessary. Build intuition from familiar ideas. Develop the mechanism, model, or derivation step by step. Show its limits and what changes when a key assumption or parameter shifts. Treat this as teaching logic, not a repetitive template.
- **Never skip the hard step.** Connect every important equation or procedural decision to the definition, assumption, or physical/logical law behind it. Show intermediate steps whenever the student must choose a model, substitute, check a condition, or see *why* a step holds. Explain what an equation *means* as well as how to manipulate it.
- **Pick worked examples that resolve a real gap.** Use examples to teach method choice, boundary cases, or common traps. For a procedure, walk through input choice, applicability checks, intermediate steps, final result, and a sanity check or interpretation. Use contrasting cases when they reveal a trade-off. Finish incomplete slide examples under stated assumptions—or explain what missing data prevents a unique answer.
- **Add background where needed.** Explain missing prerequisites right before relying on them, or link precisely to an earlier section.
- **Consolidate with purpose.** Add recaps, comparisons, and self-tests where they connect ideas or test a **what-if question** (changing a condition, reversing the question, or picking between methods). Always give self-test questions reasoned answers.

## Keep notation exact

Preserve every meaningful distinction from the source: letter case, alphabet, vectors/bold, bars, primes, indices, signs, reference directions, normalization, and units. Define important symbols on first use—including symbols inside figures. Add a shared notation table when it helps, while keeping meanings clear next to the equations.

When two sources use different conventions, state the mapping before combining them. Always check the rendered source page before calling a strange symbol a source error: PDF text extraction routinely drops minus signs, bars, primes, subscripts, and exponents.

## Cite sources, corrections, and outside research

- **Put source locations near the explanation.** Cite supplied files and PDF pages (e.g., `devices.pdf, PDF pp. 14–18`). Explain printed-vs-PDF page offsets once. Put figure sources in captions per [visuals-and-build.md](visuals-and-build.md).
- **Separate source claims from your additions.** Make it obvious what came from the slides versus your own derivations, illustrative numbers, or researched additions. A short note or label is enough; never let a source citation imply that added numbers or assumptions were in the original slides.
- **Verify and log source errors transparently.** Check any suspected mistake against the rendered source page plus an independent calculation or authoritative reference. Separate true errors from OCR glitches, alternate conventions, and intentional simplifications. Explain confirmed fixes next to the affected material, and record `source page`, `original claim`, `correction`, `evidence`, and `status` in a compact correction register (omit the register if there are no errors or ambiguities). If a passage stays ambiguous, state your chosen interpretation and note the uncertainty.
- **Research genuine gaps carefully.** When a concept has a real gap, unfamiliar result, or conflict, check standard textbooks, primary papers, or official documentation. Read the actual passage, verify its assumptions match the course model, and record the edition/section/page or stable URL (plus software version if relevant). Verify routine algebra directly.
- **Never invent facts.** If you cannot verify a result the student will rely on, mark it conditional or unresolved. Never fabricate citations, measurements, parameters, or simulation outputs; label any example numbers you choose as illustrative.

## Expand existing notes

Keep good explanations, calculations, equations, and useful figures outside the requested changes. Compare editable source files where available—an unchanged input hash does not prove the new edition kept everything. For PDF-only originals that cannot be cleanly reflowed, you can keep original pages and insert clearly labeled Typst teaching pages. Keep numbering coherent and document deliberate fixes.
