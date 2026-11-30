# Teaching specification

Use one evolving specification for planning, acceptance evidence, and resumption. A Markdown table with short detail blocks is sufficient; use structured data only if a tool needs it. Record the audience's assumed knowledge and source hashes once. For a single lecture or short chapter, keep this inside one compact `notes-log.md`; split into dedicated files for multi-chapter or resumable books.

## Identify learning objectives

Within the next chapter's complete source scope, identify mechanisms, relationships, assumptions, derivations, procedures, interpretations, limitations, and meaningful comparisons. One slide can contain several objectives; repeated presentation builds can contain one. Consolidate repeated occurrences while retaining every distinct relationship and its source locations.

Ask three questions for every slide or passage:
- What must the student be able to explain, derive, or do?
- Which reasoning or intuition did the lecturer likely supply orally?
- Which prerequisites are missing for the declared audience?

Source length does not measure importance or difficulty. Inspect equations, tables, figures, and annotations at readable resolution; failed text extraction remains an inspection task, never a reason to skip content.

## Record decisions that affect teaching

Later chapters need only provisional source scopes, topics, and dependencies. Before authoring a concept group, refine its entry:

| Field | Content |
|---|---|
| ID / source | Stable concept ID and exact file/page/region (or equivalent); include consolidated occurrences |
| Objective / prerequisites | Intended understanding or use, why it matters, prerequisite IDs or assumed knowledge, and needed bridges |
| Importance / difficulty / depth | Separate curricular importance from explanatory difficulty; choose concise, developed, or deep treatment (and for central ideas, note a changed condition or trade-off the student should be able to analyze) |
| Teaching requirements | Necessary reasoning steps, intuition, conditions, limits, misconceptions, and example or visual decisions |
| Understanding criterion | A discriminating question/action and the key elements a successful answer needs |
| Destination / state | Output anchor, acceptance evidence, and `pending`, `authored`, `checked`, or `unresolved` status |

Share notation and prerequisite entries instead of repeating them, and do not create a full field-filled record for every minor definition. Record visual choices using [visuals-and-build.md](visuals-and-build.md): specify the *relationship* to teach, not simply “add graph.”

Pair the specification with a terse **page/range disposition index**: `pending chapter analysis`, concept IDs, consolidation into other IDs, or non-substantive exclusion with a reason. Use ranges only for uniform dispositions. A page assignment tracks scope; it does not prove every concept on that page was identified.

## Allocate explanation

Plan developed explanations as the baseline for substantive concepts:
- **Curricular importance** reflects prerequisite role, course objectives, and problem-solving relevance.
- **Explanatory difficulty** reflects hidden assumptions, missing links, interacting mechanisms, and likely misconceptions.
- A central easy definition can stay concise at its point of use; a peripheral difficult idea still needs its hard step unpacked. Add depth to resolve a learning obstacle—never to hit page, word, figure, or example quotas.

Order concepts by dependencies and teach shared foundations where they first become useful, reconnecting them when a later context shifts their meaning. Add prerequisite bridges needed by the notes' own notation and derivations as well as those implied by the source. Substantial supplementary derivations should unlock a specific understanding or application.

Choose understanding criteria that separate genuine comprehension from recall: predict a mechanism under a changed condition, derive a relation with its assumptions, interpret graph regions, reconstruct connections, execute a procedure, or compare alternatives under a stated objective. For calculation or procedure objectives, test a representative application—symbolic reconstruction alone does not prove the student can choose inputs or interpret results. Several tightly linked concepts can share one criterion.
