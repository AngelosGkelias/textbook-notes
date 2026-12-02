# Chapter plan and teaching analysis

Keep one evolving plan for planning, review proof, and resumption. A plain Markdown table with short notes is enough—use JSON or YAML only if a script needs it. Record the audience's assumed background and source hashes once. For a single lecture or short chapter, keep this inside `notes-log.md`; for a multi-chapter book, keep a dedicated plan file.

## Find every course concept

Read the next chapter's full source scope before writing. Look for mechanisms, relationships, assumptions, derivations, procedures, interpretations, limits, and comparisons. One slide can hold several concepts; repeated animation builds can hold one. Merge repeats in the plan, but keep every distinct idea and every source page number.

Ask three questions for every slide or passage:
- What must the student be able to explain, derive, or solve?
- What intuition or missing steps did the lecturer likely explain out loud?
- What background is missing for the declared audience?

A short slide can hide a central or difficult idea—never judge importance by slide count. Inspect equations, tables, figures, and annotations at readable resolution. If text extraction fails, inspect the rendered page directly instead of skipping it.

## Build the chapter plan

Keep later chapters as a rough plan (source pages, topics, and order). Before writing a chapter, fill in one row per concept group:

| Concept | Source pages | Needs first | Importance | Difficulty | Must explain | Check question | Destination / Status |
|---|---|---|---|---|---|---|---|
| C3 Cutoff frequency | lec4 pp. 12–14 | C1, complex impedance | core | medium | Why $-3\text{ dB}$ is half power; $f$ vs $\omega$; behavior far above/below $f_c$; Bode plot | "If $R$ doubles, what happens to $f_c$ and why?" (must tie $\tau=RC$ to $f_c=1/(2\pi RC)$) | §2.3 · `pending` |

Use these plain status values: `pending` → `written` → `checked` (or `unresolved` when a source gap remains open).

Keep the plan clean:
- Share notation and background notes once instead of repeating them across rows.
- Do not make a full table row for every minor vocabulary term.
- Record figure decisions using [visuals-and-build.md](visuals-and-build.md): name the *relationship* the figure teaches (e.g., "crossover between Model A and Model B"), not just "add graph."

Pair the table with a short **page status index** covering every source page:
- `covered → §X` (or concept ID)
- `merged into §Y` (repeated build or duplicated slide)
- `skipped: <reason>` (title slide, agenda, pure decoration)
- `not planned yet` (later chapter)

Use page ranges only when every page in the range has the exact same status. Assigning a page to a chapter tracks scope; it does not prove you found every concept on that page.

## Decide how deeply to teach each concept

Let the concept and the learner's obstacles decide how much explanation, derivation, or illustration to give—focus purely on making the topic genuinely clear.

- **Separate importance from difficulty.** Importance means exam, prerequisite, and problem-solving value. Difficulty means hidden assumptions, interacting parts, or likely traps. A core but easy definition can be explained cleanly in a few lines at its point of use; a secondary but tricky idea still needs its hard step unpacked.
- **Order by what must be learned first.** Teach shared foundations where they first become useful, and reconnect them when a later topic uses them in a new way. Add a short **background explanation** (a local mini-refresher or a chapter opener) whenever the notes' own notation or steps assume something outside the audience's background.
- **Write check questions that test real understanding, not recall.** Ask the student to predict what happens under a changed condition, derive a relation with its assumptions, read regions of a graph, trace a mechanism, run a procedure, or pick between methods. For a calculation or procedure, include a real application—re-deriving a formula does not prove a student can choose inputs or interpret an answer. Several linked concepts can share one check question.
