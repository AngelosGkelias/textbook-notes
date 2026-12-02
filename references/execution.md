# Resuming work, effort, and delegation

## Reuse checked work on resume

Save the source inventory, chapter plan, checked sections, figure provenance, and review log (inside `notes-log.md` for a short chapter, or as separate project files for a full book). Tie each `checked` status to its source pages, prerequisites, output file, and figure inputs. Reuse script-generated JSON files instead of copying them into prose reports.

When resuming an existing project:
1. **Compare hashes first.** Run `source_assets.py diff` (or compare SHA-256 hashes). Mark changed concepts and any dependent sections stale; keep unaffected checked files byte-for-byte identical.
2. **Verify visual inspection evidence.** Identical extracted text does not prove diagrams or annotations are unchanged. Reuse a page's visual-inspection status only when it matches the current file hash; inspect changed or unproven pages directly.
3. **Keep stages separate.** Never confuse an overview scan, detailed page inspection, and a `checked` teaching review. Re-check background explanations if the target audience changed.

## Spend effort where it helps learning

Use bundled scripts for deterministic mechanics and the model for teaching and technical reasoning. Save work by reusing verified sections, automating mechanical checks, and reading only the active chapter's source pages—never by compressing explanations or skipping what-if questions.

Where model or effort controls are available and authorized, match them to how hard the topic is, and escalate bounded hard problems when a derivation, figure interpretation, or check fails. Valid model names and settings come strictly from the runtime. If a session or resource limit stops you mid-project, save finished work and record the exact remaining pages and concepts. Log runtime settings or usage only when actually visible; leave hidden telemetry unknown.

## Delegate only when authorized and worth the overhead

Parallel workers must save more work than their extra context and coordination cost; a large PDF alone is not enough reason. When delegation is authorized and clearly helpful:

- **Writing workers:** Split along conceptual dependencies. Give each worker its bounded source pages, target audience, relevant plan rows, prerequisites, notation, skill path, and owned output paths. For Typst, include `theme.typ` exports, heading rules, and an isolated build command. The lead owns shared files and final integration; workers return actual files, check proof, and open issues.
- **Review workers:** Hand over raw source pages, chapter plan, draft chapter, and rendered figures without hinting at a verdict. Ask for concrete source/note locations, any leap a first-time learner would have to supply, and local fixes. On large books, batch bounded page ranges into clean independent passes so visual and pedagogical checks stay sharp.
