---
name: textbook-notes
description: Create or expand self-contained, lecture-replacement university textbook notes, chapters, or study guides from lecture slides, PDFs, readings, or existing notes, using Typst by default. Use whenever the user wants substantial learning documents with full explanations, derivations, worked examples, and teaching visuals (compiled to PDF or Markdown), rather than brief summaries or slide decks.
metadata:
  short-description: Self-contained, lecture-replacement university notes with Typst
---

# Textbook Notes

Write self-contained university textbook notes that can replace attending the lecture for a first-time learner who knows only the stated prerequisites. Focus purely on teaching well: sources define the syllabus, not how much explanation a student needs. Reconstruct the reasoning a strong lecturer gives out loud—why each idea exists, how every derivation or mechanism works, how concepts connect, and what changes when conditions shift.

Cover every **course concept** (anything a student needs for exams, later topics, or solving problems), including appendices and late slides. Headings and formulas alone never count as coverage. Default to English and Typst unless the user asks for another language or format. Extend an existing project instead of restarting it.

Never replace a section with an outline, a summary, or "the rest follows similarly." Do not stop after a sample section to ask whether to continue unless the user asked for a sample. If a session limit interrupts work, save completed sections and record the exact pages and concepts still left.

**Scale bookkeeping to the job:** for a single lecture or short chapter, keep the source inventory, chapter plan, and review notes in one compact `notes-log.md`. For a multi-chapter or resumable book, keep them as separate project files.

## Workflow

1. **Map the sources.** Record immutable inputs with SHA-256 hashes and stable paths. Look at every PDF page visually to find topics, figures, notation, and missing background. Use overviews only to navigate; zoom in on equations, tables, and diagrams before interpreting them. Helpers are in [visuals-and-build.md](references/visuals-and-build.md).
2. **Plan the next chapter.** Follow [teaching-analysis.md](references/teaching-analysis.md) to inspect the chapter's full source scope and build one evolving chapter plan. Keep later chapters as a rough plan ordered by what must be learned first.
3. **Write one section at a time.** Use [authoring.md](references/authoring.md) for explanations, notation, and citations, [exemplar.md](references/exemplar.md) for what a full explanation looks like versus thin prose, and [visuals-and-build.md](references/visuals-and-build.md) for figures and Typst setup. Write or append one section (one concept group) per edit rather than squeezing a whole chapter into a single write. Compile a representative section early.
4. **Review against the evidence.** Follow [review.md](references/review.md) using the raw source, chapter plan, and actual notes. Check source coverage, technical accuracy, visual completeness, and whether a first-timer can learn from the text alone—treating each as a separate check. Check page by page that essential source figures are actually included or faithfully redrawn (never merely described in prose), and add figures where a diagram teaches better than text. Fix every gap and affected dependent section before marking a section `checked`. Use a clean independent review context when authorized and available.
5. **Integrate and deliver.** Reconcile notation and cross-references across chapters, compile current sources, run mechanical checks, inspect the final PDF visually, and verify source hashes. Deliver the compiled PDF and reproducible editable project with figure provenance, build commands, and any open limitations.

Repeat chapter by chapter. You are done when:
- every source page has a **page status** (`covered → §X`, `merged into §Y`, `skipped: reason`, or `not planned yet`);
- every course concept has a **full explanation** and its **check question** can be answered from the notes alone;
- every result the student will rely on is derived, verified, or cited;
- every essential figure is included, readable, and explained in the surrounding text;
- the current PDF compiles cleanly and passes visual inspection.

Keep unresolved ambiguities local and explicit instead of guessing or claiming completion. For resuming work, effort allocation, or authorized delegation, read [execution.md](references/execution.md).
