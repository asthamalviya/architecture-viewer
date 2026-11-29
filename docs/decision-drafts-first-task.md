# Draft decision entries: first task (29 November 2026)

These drafts exist because `docs/decision-log.md` was not in the repository when the decisions were made.
When the log is added, each entry below is copied into it using the log's own template and given the next free ID,
and this file is deleted.

Fields follow the kickoff prompt: context, criteria, options scored, decision, why the others were rejected, who agreed it.
Scores: 3 = good, 2 = acceptable, 1 = poor, against each criterion.

**Please check before copying:** the reasons below are the trade-offs Claude set out. You accepted the recommendations.
Rewrite any reason you would put differently, so the log states your reasoning and you can defend it at review.

---

## Dxx: Repository layout

**Context.** The project has a Python scanner, a TypeScript viewer, a local server and an MCP server, plus docs,
tests and sample repositories. The layout must make the scanner, model and layering code easy to isolate for the
NFR6 quality gates, and must allow a TypeScript scanner (FR2) to be added later.

**Criteria.** Explainability; CI simplicity; ease of scoping the quality gates; cost of adding TypeScript later;
usefulness of the tool's own structure when the viewer is run on itself (K27).

| Criterion | A1 one project per language | A2 one project per container | A3 separate repositories |
|---|---|---|---|
| Explainability | 3 | 2 | 1 |
| CI simplicity | 3 | 2 | 1 |
| Gate scoping | 2 | 3 | 3 |
| Adding TypeScript | 3 | 3 | 2 |
| Dogfooding (K27) | 3 | 3 | 1 |
| **Total** | **14** | 13 | 8 |

**Decision.** A1: one Python project (`python/`, with `model`, `scanner`, `layering`, `metrics`, `server` and `mcp`
subpackages) and one TypeScript project (`viewer/`). The shared JSON Schema sits in `model/`; sample repositories and
golden models in `samples/`; NFR1 ground truth in `accuracy/`; diagrams in `docs/architecture/`.

**Why the others were rejected.**
- A2: four or more build files for little gain; gate scoping in A1 needs only configured paths.
- A3: changes would span repositories, CI would be split, and the viewer could not be run on the whole tool.

**Agreed by.** astha.malviya, 29 November 2026. To be reviewed with James Maguire at the Sprint 1 review.

---

## Dxx: Shared JSON dependency model, version 1 (relates to D06)

**Context.** The scanner writes, and the viewer, layering checks and MCP server read, one shared model. FR2 requires
that TypeScript can be added without changing it. FR3 needs drill-down and open-at-source; FR4 needs dependencies
that can be checked against a policy; FR5 needs metrics where missing data is "unknown", never a score.

**Criteria.** Language neutrality (FR2); drill-down support (FR3); suitability for layering checks (FR4);
ease of diffing two models (agent changes); explainability.

| Criterion | B1 flat graph | B2 nested tree | B3 JSON Graph Format envelope |
|---|---|---|---|
| Language neutrality | 3 | 3 | 3 |
| Drill-down | 2 | 3 | 2 |
| Layering checks | 3 | 1 | 3 |
| Diffing models | 3 | 2 | 3 |
| Explainability | 3 | 3 | 2 |
| **Total** | **14** | 12 | 13 |

**Decision.** B1: a flat graph defined by a JSON Schema with a `schemaVersion`.
- `nodes[]` with generic kinds (`component`, `module`, `type`, `member`, `external`) and a `parent` link.
- Node IDs are repository-relative paths, plus `::` and the symbol path for symbols inside a file.
- `edges[]` with `source`, `target`, `kind` and `evidence` (file, line, source text). An edge targets the most
  precise node the scanner can resolve.
- Language-specific detail only in an open `attributes` object (for example `typeOnly`).
- `unresolved[]` for dynamic imports, so the known limitation stays visible.
- `metrics` keyed by node ID; a missing entry means "unknown".
- Layering violations are computed from the model and the policy, not stored.
- New edge kinds or metric keys are additive (minor version) changes.

**Why the others were rejected.**
- B2: dependencies are spread across the tree, so layering checks and diffs must walk it first.
- B3: adds a second layer of conventions to explain, and we would still need all of our own conventions inside it.

**Agreed by.** astha.malviya, 29 November 2026. To be reviewed with James Maguire at the Sprint 1 review.

---

## Dxx: CI quality-gate strategy (relates to D09)

**Context.** NFR6 requires line coverage of 80% or higher and a mutation score of 70% or higher on the scanner,
model and layering code, enforced as CI gates. The user interface gets end-to-end tests instead of mutation testing.

**Criteria.** Enforces NFR6 as blocking gates; feedback time; simplicity; evidence produced.

| Criterion | C1 everything on every pull request | C2 fast and slow split | C3 mutation testing nightly only |
|---|---|---|---|
| Enforces NFR6 | 3 | 2 | 1 |
| Feedback time | 2 (falls as code grows) | 3 | 3 |
| Simplicity | 3 | 2 | 3 |
| Evidence produced | 3 | 3 | 2 |
| **Total** | **11** | 10 | 9 |

**Decision.** C1: every pull request runs the Python tests with the coverage gate, a full mutmut run with the
mutation gate, the viewer unit tests and the end-to-end tests. All are required to merge.
- Both gates apply only to `archviewer.model`, `archviewer.scanner` and `archviewer.layering`. Other packages are
  measured and reported but do not fail the build.
- A small, tested script reads mutmut's results and fails below 70% (to be confirmed against mutmut's current
  documentation when built).
- Each run uploads coverage, mutation and end-to-end reports as artefacts, for the evidence tracker.
- **Review trigger:** if the mutation job takes more than about 10 minutes, raise a new decision to move to C2.

**Why the others were rejected.**
- C2: more complex, and a mutation score over changed modules only can mislead on pull requests. Kept as the fallback.
- C3: mutation testing would not block merges, which is a weak reading of "enforced as CI gates".

**Agreed by.** astha.malviya, 29 November 2026. To be reviewed with James Maguire at the Sprint 1 review.

---

## Dxx: C4 diagram notation

**Context.** `docs/architecture/` needs C4 context and container diagrams as text, kept up to date every sprint,
and compared each sprint with what the viewer shows of its own code (K27).

**Criteria.** Renders where reviews happen; C4 fidelity; tooling needed; support for the drift comparison (K27).

| Criterion | D1 Mermaid C4 | D2 Structurizr DSL | D3 C4-PlantUML |
|---|---|---|---|
| Renders where reviewed | 3 | 1 | 1 |
| C4 fidelity | 2 | 3 | 2 |
| Tooling needed | 3 | 1 | 1 |
| Drift comparison | 2 | 3 | 2 |
| **Total** | **10** | 8 | 6 |

**Decision.** D1: Mermaid C4 diagrams in Markdown files under `docs/architecture/`.

**Why the others were rejected.**
- D2: the strongest model, but it needs extra tooling to render and is not shown in place on the Git host.
  Revisit if we want the drift comparison automated rather than visual.
- D3: needs a PlantUML server or Java, and PlantUML's licence editions would need checking.

**Agreed by.** astha.malviya, 29 November 2026. To be reviewed with James Maguire at the Sprint 1 review.

---

## Dxx: Runtime topology (relates to D10)

**Context.** FR7 needs Claude Code to read the viewer's current view and regenerate the model. A browser page cannot
be queried directly, so a local process must hold the view state. NFR5 needs every agent action logged.

**Criteria.** Viewer usable without Claude Code; number of moving parts; one place for the audit log (NFR5).

| Criterion | E1 local server plus separate MCP server | E2 one process does both |
|---|---|---|
| Viewer without Claude Code | 3 | 1 |
| Moving parts | 2 | 3 |
| Single audit log | 3 | 3 |
| **Total** | **8** | 7 |

**Decision.** E1: a local Python HTTP server serves the viewer and model, runs layering checks and metric import,
holds the current view and writes the audit log. A separate Python MCP server (stdio, started by Claude Code) calls it
over localhost. Both bind to localhost only (NFR4).

**Why the others were rejected.**
- E2: the viewer would only work while a Claude Code session is running, which does not suit the pilot.

**Agreed by.** astha.malviya, 29 November 2026. To be reviewed with James Maguire at the Sprint 1 review.

---

## Draft AI use log row (for section 8 of the evidence tracker)

| Task | What Claude produced | Accepted, changed or rejected | How it was checked |
|---|---|---|---|
| First task: repository layout, JSON model, CI gates, C4 diagrams, runtime topology | Options with trade-offs and recommendations for five decisions; an example model; draft Mermaid C4 context and container diagrams; licence flags for elkjs and axe-core | All five recommendations accepted (A1, B1, C1, D1, E1). Open questions still to answer (see below) | Reviewed by me against the kickoff prompt. Not yet checked against `docs/proposal.md`, which was missing. To be reviewed with James at the Sprint 1 review |

---

## Open questions (not yet decided)

1. **CI host:** GitHub Actions, or Version 1's CI?
2. **NFR1 ground truth for the pilot repository (D04):** may it be committed here, or must it stay outside?
3. **What a "component" is:** a directory, or a grouping defined by the layering policy?
4. **elkjs licence (D07):** EPL-2.0 is weak copyleft. Check it with Version 1 before D07 is decided; dagre (MIT) is the
   alternative.
5. **@axe-core/playwright licence (NFR3):** MPL-2.0 is weak copyleft. Check it with Version 1 at the same time.
6. **Missing docs:** add `proposal.md`, `decision-log.md` and `evidence-tracker.md`, so these drafts can be checked
   against the proposal and moved into the log.
