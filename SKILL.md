---
name: textbook-notes
description: Create or expand self-contained, lecture-replacement university textbook notes, chapters, or study guides from lecture slides, PDFs, readings, or existing notes, using Typst by default. Use whenever the user wants substantial learning documents with developed explanations, derivations, worked examples, and teaching visuals (compiled to PDF or Markdown), rather than brief summaries or slide decks.
metadata:
  short-description: Self-contained, lecture-replacement university notes with Typst
---

# Textbook Notes

Produce self-contained university textbook notes that can replace attending the lecture for a first-time learner with only the declared prerequisites. Sources define the curriculum, not the amount of explanation needed: reconstruct the oral reasoning a strong lecturer supplies—why definitions exist, how mechanisms and derivations work, how ideas connect, and what changes when assumptions or parameters shift.

Cover every distinct substantive concept, including appendices and late material. Headings and formulas alone do not establish coverage. Default to English and Typst unless the user specifies otherwise. Extend an existing project rather than restarting it.

**Scale bookkeeping to the task:** for a single lecture or short chapter, keep the source inventory, teaching specification, and review findings in one compact `notes-log.md`; for multi-chapter or resumable books, persist them as separate project records.

## Workflow

1. **Map the collection.** Inventory immutable inputs with hashes and stable locations. Survey every PDF page visually to locate topics, graphical content, notation, and prerequisites; overviews are for navigation, so inspect dense details at readable resolution before interpreting them. PDF and input helpers are in [visuals-and-build.md](references/visuals-and-build.md).
2. **Plan the next chapter.** Follow [teaching-analysis.md](references/teaching-analysis.md): inspect its full source scope and refine one evolving teaching specification. Keep later chapters provisional, ordered by prerequisites.
3. **Write and check sections.** Use [authoring.md](references/authoring.md) for explanations, notation, and attribution, and [visuals-and-build.md](references/visuals-and-build.md) to choose figure tools and build the Typst project. Develop reasoning, worked examples, and essential visuals together. Compile a representative section early.
4. **Review the evidence.** Apply [review.md](references/review.md) to the raw source, specification, and actual notes. Audit source coverage, technical accuracy, and first-time-learner teachability (including transfer to changed cases) as distinct questions. Check page by page that essential source figures are actually included or faithfully replaced rather than merely described in prose, and add visuals where a process or relationship is clearer graphically. Repair failed criteria and affected dependencies before accepting a section; use clean independent review contexts when authorized and available.
5. **Integrate and deliver.** Reconcile notation and cross-references, compile current sources, inspect the final PDF visually, and verify input hashes. Deliver the PDF and reproducible editable project with asset provenance, build commands, and material limitations.

Repeat chapter by chapter. Completion requires a disposition for every source page, developed treatment and fulfilled understanding criteria for every substantive concept, supported consequential results, interpreted essential visuals, and a readable current PDF. Localize unresolved ambiguities; if work remains, record its exact scope instead of claiming completion.

For resumption, effort allocation, or authorized delegation, read [execution.md](references/execution.md).
