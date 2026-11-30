# Figures and reproducible Typst builds

## Select visuals by learning purpose

Record each consequential visual decision in the teaching specification:

- **Essential:** needed to interpret, reconstruct, or use a concept. Reuse the source visual or replace it with a clearer equivalent that preserves every learning-relevant relationship.
- **Optional:** adds a distinct insight worth its production and review effort.
- **Redundant:** the same relationships survive at an identified destination. Sharing a topic does not establish redundancy.
- **Unnecessary or unsuitable:** no teaching purpose, or misleading/incomplete/illegible. Repair or replace if essential; otherwise exclude with a reason.

Favor source graphs and figures when they are clear and faithful, and do not hesitate to create a new figure when no source visual exists, when a mechanism or comparison is far clearer graphically than in prose, or when the existing figure is insufficient. Missing equations or calibration data need not prevent reusing a qualitative source graph. A single-model illustration cannot replace a comparison whose crossover, relative timing, or parameter behavior is the learning objective.

Interpret every included figure in adjacent prose. For graphs, explain axes, units or normalization, relevant regions, key points, parameter effects, and supported conclusions. Distinguish measurements, simulations, analytical curves, and illustrative sketches. Preserve supplied uncertainty and avoid inferring unsupported quantitative relationships.

Captions should state the takeaway and relevant conditions, plus either the source file/page with “cropped” or “adapted,” or an original illustrative-model label. Inspect every new or revised figure and crop at readable resolution and final display size. Preserve all meaningful marks; split dense panels instead of shrinking labels (keep labels around 8–10 pt at book scale).

## Choose a figure tool

Pick the simplest exact renderer that represents the required relationships and labels accurately, and keep all generating scripts, data, parameters, and editable sources alongside the project. Image generation is unsuitable for authoritative plots, circuits, logic, timing, or other exact technical structure.

- **Scientific and analytical plots:** Use Python (`matplotlib`, exporting SVG or ≥300 DPI PNG with palette and typography matched to the document) or native Typst plotting packages (`cetz-plot`, `lilaq`, with pinned versions). Verify axes, units, parameters, and representative points per [review.md](review.md).
- **Conceptual, algorithmic, and architecture diagrams:** Use native Typst shapes for simple block diagrams, [CeTZ](https://typst.app/universe/package/cetz/) for structured geometry/plots, [Fletcher](https://typst.app/universe/package/fletcher/) for node-and-arrow diagrams (datapaths, state machines, flowcharts), or Graphviz/SVG when layout automation helps. Keep native Typst figures editable and pin package versions in imports.
- **Specialized engineering diagrams (e.g., standard circuits):** Use [CircuitikZ](https://ctan.org/pkg/circuitikz) when standard schematic symbols matter, or [TikZ](https://ctan.org/pkg/pgf) when its libraries fit a specialized figure or existing TikZ source is reused. Wrap the drawing in a tight `preview` document (`\usepackage[active,tightpage]{preview}`), compile to PDF, export SVG, and keep the `.tex` source alongside it:

```sh
mkdir -p build
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode -output-directory=build figures/diagram.tex
pdftocairo -svg build/diagram.pdf figures/diagram.svg
```

Include vector or raster figures with `teaching-figure("figures/diagram.svg", ...)` (or pass native Typst diagram content directly to `teaching-figure`). Establish nodes, terminals, transitions, Boolean behavior, or timed events before drawing, and always inspect the figure at its final rendered size.

## Source inventory and PDF helpers

Run these scripts from the installed skill directory, substituting actual project paths. Dependencies: Python 3.10+, `pypdf`, Pillow, and Poppler (`pdftoppm`).

```sh
python scripts/source_assets.py inventory --out PROJECT/source-inventory SOURCE.pdf [NOTES.md ...]
python scripts/source_assets.py crop --source SOURCE.pdf --page 12 --bounds 0.1 0.2 0.9 0.8 --out PROJECT/figures/source
python scripts/source_assets.py verify PROJECT/source-inventory/inventory.json
python scripts/source_assets.py diff PROJECT/source-inventory/inventory.json [EXTRA_SOURCES...]
```

- **Immutable source inventory:** `inventory` records SHA-256 hashes for PDFs and non-PDF files (`.md`, `.tex`, `.pptx`, images, etc.), plus PDF page geometry/rotation, embedded-image counts, and page-marked text. Pass explicit input paths so generated PDFs never enter the source set; existing baselines are not overwritten. Use `diff` on resume to report unchanged, changed (with page-level text/geometry diffs), missing, and untracked files.
- **Measured crops:** Bounds are normalized `left top right bottom` on the upright visible page using 1-based PDF page numbers. The helper normalizes rotation/crop-box offsets and writes PDF, PNG, and JSON provenance with content-dependent filenames. Inspect the full page before choosing bounds, then inspect the resulting PNG. Embed PNG crops by default (cropped PDFs can retain hidden searchable slide text); if embedding PDF crops, test compiler support and verify no hidden text leaks into extracted output.
- **Non-PDF inputs:** For `.pptx` or `.docx` sources, convert a working copy to PDF (e.g., `libreoffice --headless --convert-to pdf`) before visual surveying and cropping, while hashing the original input file. For Markdown, LaTeX, or standalone image sources, hash the immutable originals directly and record stable paths and line/file anchors in the project log.

## Typst setup

Reuse an existing project or copy `assets/typst-starter/`, replacing its demonstration content. Keep chapters, source/original figures, inventory, and review logs organized cleanly apart from final deliverables.

Apply the starter's exported theme via `#show: textbook.with(...)` (importing a module's top-level `set` rules does not apply them to the caller). Use one level-1 heading per chapter—chapter numbering, page breaks, running headers, booktabs tables, and styled code blocks are handled by `theme.typ`, which also exports:
- `source-note(file, pages)` — inline source page attribution tag
- `definition(title, body)` and `theorem(title, kind: "Key Result", body)` — formal definitions and key results
- `worked-example(title, body)` — clearly delimited worked applications
- `pitfall(title: "Common Mistake", body)` (alias `teaching-note`) — cautions, assumptions, and misconceptions
- `teaching-figure(path-or-content, caption, source: none, width: 85%)` — figures from file paths or native Typst diagrams
- `qa(question, answer)` — answered self-test prompts with reasoned guidance

Compile a representative section early with the bundled helper (uses the Typst CLI or the current Python interpreter's `typst` binding; errors fail loudly instead of silently converting formats):

```sh
python scripts/compile_typst.py --root PROJECT PROJECT/main.typ PROJECT/output/notes.pdf
```

Test fonts, math rendering, and image formats early—Typst syntax differs from LaTeX. Keep dependencies local where practical. Use standalone TeX assets for specialized figures when needed; move the whole book to LaTeX only for a concrete book-level requirement that Typst plus assets cannot meet. If no Typst compiler is available, preserve the editable project and report the native build as blocked.

For version-specific Typst details, consult official [image](https://typst.app/docs/reference/visualize/image/), [figure](https://typst.app/docs/reference/model/figure/), [heading](https://typst.app/docs/reference/model/heading/), or [PDF export](https://typst.app/docs/reference/pdf/) documentation.

## Inspect and deliver

```sh
python scripts/review_pdf.py PROJECT/output/notes.pdf --out PROJECT/review
python scripts/review_pdf.py PROJECT/output/notes.pdf --pages 3,7-10 --scale 1600 --out PROJECT/review/changed
python scripts/review_pdf.py --images CROP.png FIGURE.png --out PROJECT/review/figures
python scripts/audit_project.py PROJECT --inventory PROJECT/source-inventory/inventory.json --pdf PROJECT/output/notes.pdf
```

`audit_project.py` runs deterministic pre-flight checks (source hash integrity, referenced figure existence, sidecar crop provenance, duplicated reference supplements like `Equation Equation`, and PDF replacement-character heuristics); `review_pdf.py` renders adaptive portrait/landscape contact sheets and `review-report.json`. Neither establishes visual, mathematical, or pedagogical correctness on its own:
- Inspect every final page at overview scale, then inspect dense, changed, or suspicious pages and figures at readable resolution.
- Check symbols, equations, captions, tables, figure sizing/placement, orphans, sparse pages, missing glyphs, and unresolved references. Record concrete inspection findings (text-length heuristics cannot judge figure-heavy pages).

Deliver a clean, reproducible package:
- **Include:** current compiled PDF, editable Typst sources, included crop provenance, figure generators/data or editable diagrams, consequential verification scripts, and `compile_typst.py` if used by the build.
- **Document:** actual build/generation commands, tool versions, fonts, dependencies, seeds where relevant, and any material limitations.
- **Verify before handoff:** rebuild the final native entrypoint with current assets from the recorded root and inspect that resulting PDF; use project-relative paths, remove temporary worker files, and keep diagnostic review intermediates out of deliverables.
