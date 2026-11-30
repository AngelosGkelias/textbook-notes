# Resumption, effort allocation, and delegation

## Reuse accepted work

Persist the source inventory, teaching specification, accepted sections, asset provenance, and check results (in one compact `notes-log.md` for a single short chapter, or separate records for a multi-chapter book). Link acceptance to the relevant source ranges, prerequisites, output files, and figure inputs. Reuse helper-generated records rather than duplicating them in prose reports.

On resume:
1. **Compare hashes first.** Invalidate changed concepts and any downstream dependents; preserve unaffected sections and checks byte-for-byte.
2. **Verify visual-inspection evidence.** Equal extracted text does not establish unchanged diagrams or annotations. Reuse visual-inspection status only with matching page/render evidence tied to the current hash; inspect changed or unproven pages directly.
3. **Keep stages distinct.** Never conflate overview surveying, detailed page inspection, and teaching acceptance. Re-check prerequisite bridges if audience assumptions changed.

## Allocate effort sensibly

Use bundled scripts for deterministic mechanics and the configured model for pedagogical and technical reasoning. Save effort by reusing verified material, automating repetitive checks, and keeping source reads local to the active chapter—not by cutting explanation depth or skipping transfer probes.

Where model or effort selection is available and authorized, match settings to the difficulty of the task and escalate bounded hard problems when reconstruction, interpretation, or verification fails. Model names, account access, and valid settings come strictly from the runtime. If a resource or session limit interrupts progress, save completed work and record the exact remaining scope. Record settings or usage only when exposed and relevant; leave unavailable telemetry unknown.

## Delegate only when authorized and useful

Parallelism must justify repeated context and coordination cost; a large source alone is insufficient. When delegation is authorized and clearly helpful:

- **For authoring:** Partition along conceptual dependencies. Give each worker bounded raw source scope, audience assumptions, relevant specification/prerequisites/notation, the skill path, and owned section/asset/record paths. For Typst, include `theme.typ` exports, heading conventions, and an isolated build command. The lead owns shared files and integration; workers return actual artifacts, acceptance/check evidence, and unresolved issues.
- **For review:** Provide raw source pages, teaching specification, draft chapter, and rendered figures without steering toward a verdict. Request concrete source/output evidence, missing reasoning a first-time learner would have to supply, and local repairs. On large documents, batch bounded page ranges into clean independent contexts to keep visual and pedagogical checks sharp.
