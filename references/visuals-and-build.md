# Figures, source helpers, and Typst builds

## Choose visuals by what they teach

Record every important figure choice in the chapter plan:
- **Essential:** needed to understand, derive, or apply a concept. Crop the source figure cleanly or redraw a clearer version that keeps every learning-relevant relationship.
- **Optional:** adds a distinct insight worth the effort to make and check.
- **Redundant:** the exact same relationships already appear at a named section in the notes. Sharing a topic does not make two figures redundant.
- **Unnecessary or unsuitable:** no teaching value, or misleading/illegible. Repair or replace if essential; otherwise skip with a reason.

Prefer clean source figures when they are clear and accurate, and create a new figure whenever no source visual exists, when a mechanism or comparison is much clearer visually than in prose, or when the slide figure is incomplete or illegible. Missing equations or calibration data do not stop you from reusing a qualitative source graph. A single-curve sketch cannot replace a two-curve comparison when crossover, timing, or parameter differences are the point.

Always explain included figures in the surrounding text. For graphs, walk through the axes, units or normalization, distinct regions, key points, parameter effects, and what conclusions follow. State clearly whether a plot shows measured data, a simulation, an analytical curve, or an illustrative sketch. Keep supplied uncertainty intact and never invent exact numbers from a qualitative sketch.

Write captions that state the takeaway and key conditions, plus either the source file/page with "cropped" or "adapted," or an original-model label. Inspect every new or cropped figure at readable resolution and at its final page size. Keep all meaningful marks legible—split crowded panels instead of shrinking labels below ~8–10 pt at book scale.

## Pick the right drawing tool

Use the simplest exact tool that represents the needed structure accurately. Keep every generating script, data file, parameter list, and editable source in the project. Never use AI image generation for plots, circuits, logic diagrams, timing charts, or any exact technical figure.

- **Scientific and analytical plots:** Use Python (`matplotlib`, exporting SVG or ≥300 DPI PNG styled to match the theme) or native Typst plotting (`cetz-plot`, `lilaq`, with pinned versions). Verify axes, units, parameters, and key points per [review.md](review.md).
- **Conceptual, algorithmic, and architecture diagrams:** Use native Typst shapes for simple block diagrams, [CeTZ](https://typst.app/universe/package/cetz/) for structured geometry, [Fletcher](https://typst.app/universe/package/fletcher/) for node-and-arrow diagrams (datapaths, state machines, flowcharts), or Graphviz/SVG when auto-layout helps. Keep Typst figures editable and pin package versions.
- **Domain-standard engineering diagrams (e.g., circuits):** Use [CircuitikZ](https://ctan.org/pkg/circuitikz) when standard schematic symbols matter, or [TikZ](https://ctan.org/pkg/pgf) when specialized libraries or existing TikZ code fit. Compile inside a tight `preview` wrapper (`\usepackage[active,tightpage]{preview}`), export to SVG, and keep the `.tex` source:

```sh
mkdir -p build
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory=build figures/diagram.tex
pdftocairo -svg build/diagram.pdf figures/diagram.svg
```

Embed files or native Typst diagrams with `teaching-figure(...)`. Nail down all nodes, terminals, transitions, or events before drawing, and always inspect the figure at final size.

## Source inventory and PDF helpers

Run these commands from the installed skill directory (requires Python 3.10+, `pypdf`, Pillow, and Poppler `pdftoppm`):

```sh
python3 scripts/source_assets.py inventory --out PROJECT/source-inventory SOURCE.pdf [NOTES.md ...]
python3 scripts/source_assets.py crop --source SOURCE.pdf --page 12 --bounds 0.1 0.2 0.9 0.8 --out PROJECT/figures/source
python3 scripts/source_assets.py verify PROJECT/source-inventory/inventory.json
python3 scripts/source_assets.py diff PROJECT/source-inventory/inventory.json [EXTRA_SOURCES...]
```

- **Immutable inventory:** `inventory` logs SHA-256 hashes for PDFs and non-PDF files (`.md`, `.tex`, `.pptx`, images, etc.), plus PDF page geometry, rotation, embedded-image counts, and page-numbered text. Pass explicit paths so generated PDFs never enter the source set; existing baselines are never overwritten. Run `diff` on resume to list unchanged, changed (with page-level diffs), missing, and untracked files.
- **Measured crops:** Pass normalized `left top right bottom` bounds on the upright visible page using 1-based PDF page numbers. The script handles rotation and crop-box offsets and writes a cropped PDF, PNG, and JSON provenance file. Inspect the full page before choosing bounds, then inspect the resulting PNG. Embed PNG crops by default (cropped PDFs can retain hidden searchable slide text); if you embed a PDF crop, verify no hidden text leaks into extracted output.
- **Non-PDF inputs:** Convert `.pptx` or `.docx` working copies to PDF (e.g., `libreoffice --headless --convert-to pdf`) for visual inspection and cropping, while hashing the untouched original. Hash Markdown, LaTeX, and image inputs directly and record file/line anchors in your log.

## Typst project setup

Extend an existing project or copy `assets/typst-starter/` and replace its demo chapter. Keep chapters, source crops, original figures, inventory, and review logs cleanly separated from final deliverables.

Apply the theme with `#show: textbook.with(...)` (importing a module does not apply its top-level `set` rules to the caller). Use one level-1 heading per chapter—`theme.typ` handles chapter numbering, page breaks, dynamic running headers, Roman-numeral TOC, chapter-scoped equation numbering, booktabs tables, and styled code blocks. It also exports:
- `source-note(file, pages)` — inline source page tag
- `definition(title, body)` and `theorem(title, body, kind: "Key Result")` — definitions and framed results
- `worked-example(title, body)` — clearly delimited worked applications
- `pitfall(title: "Common Mistake", body)` (alias `teaching-note`) — traps, limits, and cautions
- `teaching-figure(path-or-content, caption, source: none, width: 85%)` — file or native Typst figures
- `qa(question, answer)` — self-test prompts with reasoned answers

Compile a representative section early using the bundled helper (uses Typst CLI or the Python `typst` binding; fails loudly on errors):

```sh
python3 scripts/compile_typst.py --root PROJECT PROJECT/main.typ PROJECT/output/notes.pdf
```

Check fonts, math syntax, and images early—Typst syntax differs from LaTeX. Keep dependencies local where practical. Use standalone TeX assets for specialized figures; switch the whole book to LaTeX only for a concrete book-level requirement Typst cannot meet. If no Typst compiler is available, keep the editable project intact and report the PDF build as blocked.

For version-specific Typst syntax, check the official [image](https://typst.app/docs/reference/visualize/image/), [figure](https://typst.app/docs/reference/model/figure/), [heading](https://typst.app/docs/reference/model/heading/), or [PDF export](https://typst.app/docs/reference/pdf/) docs.

## Inspect and deliver

```sh
python3 scripts/review_pdf.py PROJECT/output/notes.pdf --out PROJECT/review
python3 scripts/review_pdf.py PROJECT/output/notes.pdf --pages 3,7-10 --scale 1600 --out PROJECT/review/changed
python3 scripts/review_pdf.py --images CROP.png FIGURE.png --out PROJECT/review/figures
python3 scripts/audit_project.py PROJECT --inventory PROJECT/source-inventory/inventory.json --pdf PROJECT/output/notes.pdf
```

`audit_project.py` checks source hashes, figure paths, crop provenance, duplicate reference labels (`Equation Equation`), hand-waving phrases (`"see slides"`, `"clearly"`), and neutral document stats. `review_pdf.py` builds portrait/landscape contact sheets and `review-report.json`. Neither script replaces reading the notes and inspecting the PDF visually:

- Open every contact sheet, then zoom in on dense, changed, or suspicious pages and figures.
- Check equations, symbols, captions, tables, figure sizing, orphan headings, blank/sparse pages, missing glyphs, and broken references. Record what you actually saw.

Deliver a clean, reproducible package:
- **Include:** current compiled PDF, editable Typst sources, crop provenance JSONs, figure scripts/data or editable diagrams, verification scripts, and `compile_typst.py` if needed.
- **Document:** exact build and figure-generation commands, tool versions, fonts, dependencies, random seeds (if any), and open limitations.
- **Verify before handoff:** rebuild the final PDF from the project root with current assets and inspect that PDF. Use project-relative paths, remove temporary worker files, and keep diagnostic review folders out of deliverables.
