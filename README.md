# Textbook Notes

An agent skill for turning university lecture slides, PDFs, readings, or existing notes into **self-contained, lecture-replacement textbook notes** compiled with [Typst](https://typst.app/).

Rather than summarizing slides into telegraphic bullet points, this skill guides agents to reconstruct the reasoning a strong lecturer supplies orally—motivation, intuition, derivations, worked applications, boundary cases, and interpreted visuals—while keeping claims grounded in immutable source materials.

## What It Does

1. **Maps and inventories inputs** with SHA-256 hashes, page-numbered text, and visual surveys of every PDF page (plus support for `.pptx`, `.docx`, Markdown, LaTeX, and image sources).
2. **Plans by learning dependencies** using an evolving teaching specification that separates curricular importance from explanatory difficulty and defines concrete understanding criteria.
3. **Authors book-quality Typst chapters** with preserved notation, clear provenance (distinguishing source claims, added derivations, illustrative values, and verified corrections), and purposeful worked examples.
4. **Reviews coverage, accuracy, visuals, and teachability** separately—checking that essential figures are actually included (never merely described in prose) and that a first-time learner can apply central ideas to changed cases.
5. **Integrates and verifies deliverables** with deterministic pre-flight checks, adaptive contact sheets, and reproducible Typst builds.

## Repository Layout

```text
textbook-notes/
├── SKILL.md                     # Skill entrypoint and 5-step workflow
├── agents/
│   └── openai.yaml              # Skill UI metadata and default prompt
├── references/
│   ├── teaching-analysis.md     # Chapter plan, page status, and check questions
│   ├── authoring.md             # Explanations, notation, attribution, corrections
│   ├── exemplar.md              # Side-by-side thin prose vs. full explanation
│   ├── visuals-and-build.md     # Figure selection/tools, PDF helpers, Typst build
│   ├── review.md                # Coverage, thin-text checks, depth scale, math checks
│   └── execution.md             # Hash-based resumption, effort, and delegation
├── assets/typst-starter/
│   ├── theme.typ                # Editorial monograph Typst theme & callout primitives
│   ├── main.typ                 # Replaceable demonstration chapter
│   ├── generate_demo_curve.py   # Stdlib SVG generator for the starter curve
│   └── demo-curve.svg           # Generated analytical figure
├── scripts/
│   ├── source_assets.py         # Immutable inventory, resume diff, and measured PDF crops
│   ├── compile_typst.py         # Typst CLI / Python binding compiler wrapper
│   ├── review_pdf.py            # Adaptive portrait/landscape contact sheets & diagnostics
│   └── audit_project.py         # Deterministic pre-flight mechanical project audit
└── evals/
    ├── README.md                # Maintenance evaluation guide
    ├── make_fixtures.py         # Synthetic PDF, comparison, and resume fixture generator
    ├── rubric.json              # Grading rubric and audit dimensions
    └── test_package.py          # Mechanical package and helper regression suite
```

## Typst Starter Theme

[assets/typst-starter/theme.typ](assets/typst-starter/theme.typ) uses Typst's embedded fonts (`Libertinus Serif` and `DejaVu Sans Mono`) for zero-warning portability and exports:

- `#show: textbook.with(...)` — editorial title page, Roman-numeral frontmatter TOC, dynamic chapter running headers, chapter-scoped equation numbering, booktabs tables, and styled code blocks.
- `source-note(file, pages)` — inline source page attribution tag.
- `definition(title, body)` and `theorem(title, body, kind: "Key Result")` — formal definitions and framed key results.
- `worked-example(title, body)` and `pitfall(title: "Common Mistake", body)` — clearly delimited applications and cautions.
- `teaching-figure(path-or-content, caption, source: none, width: 85%)` — figures from image paths or native Typst diagrams.
- `qa(question, answer)` — answered self-test prompts with reasoned guidance.

## Helper Scripts

Run from the skill root (substituting your project paths):

```sh
# 1. Create an immutable hash baseline (PDFs and non-PDF sources)
python3 scripts/source_assets.py inventory --out PROJECT/source-inventory SOURCE.pdf

# 2. Detect changed/missing/untracked sources on resume
python3 scripts/source_assets.py diff PROJECT/source-inventory/inventory.json

# 3. Extract a measured upright crop with JSON provenance
python3 scripts/source_assets.py crop --source SOURCE.pdf --page 12 --bounds 0.1 0.2 0.9 0.8 --out PROJECT/figures/source

# 4. Compile Typst sources cleanly
python3 scripts/compile_typst.py --root PROJECT PROJECT/main.typ PROJECT/output/notes.pdf

# 5. Render contact sheets + heuristic PDF diagnostics
python3 scripts/review_pdf.py PROJECT/output/notes.pdf --out PROJECT/review

# 6. Run deterministic pre-flight mechanical checks
python3 scripts/audit_project.py PROJECT --inventory PROJECT/source-inventory/inventory.json --pdf PROJECT/output/notes.pdf
```

## Requirements

- **Typst** CLI (or Python `typst` binding) for compiling `.typ` notes to PDF.
- **Python 3.10+**, `pypdf`, `Pillow`, and **Poppler** (`pdftoppm`) for PDF inventory, cropping, and visual contact sheets.
- Optional: `matplotlib` / `pdflatex` + `pdftocairo` (for scientific plots or CircuitikZ/TikZ figures), LibreOffice (for converting `.pptx`/`.docx` slides to PDF).

## Running Package Tests

```sh
uv run --with pypdf --with pillow --with reportlab python3 evals/test_package.py
```

See [evals/README.md](evals/README.md) for running full behavioral teaching evaluations against [evals/rubric.json](evals/rubric.json).
