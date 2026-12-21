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

# Sprint 1 decisions

## Dxx: Python version (S1-02)

**Context.** The scanner, model, layering, server and MCP code are written in Python. The scanner uses Python's `ast`
module, which only parses syntax up to the version of the interpreter running it, so our Python must be at least as
new as any repository we scan, including the pilot repository (D04). The project runs to the end of week 12.

**Criteria.** Bug-fix support for the whole project; can parse the syntax of the repositories we scan; tool support.

| Criterion | 3.13 | 3.14 | 3.15 |
|---|---|---|---|
| Bug-fix support for the project | 1 (security fixes only from about October 2026) | 3 (until about October 2027) | 3 (until about October 2028) |
| Parses newer syntax | 2 | 3 | 3 |
| Tool support | 3 | 3 | 2 (newest; some tools may lag) |
| **Total** | 6 | **9** | 8 |

**Decision.** Python 3.14, one version only (no CI test matrix), because this is a local tool rather than a library.

**Why the others were rejected.**
- 3.13: no longer gets bug fixes during the project.
- 3.15: released October 2026; tools we need may not support it yet.

**Follow-ups.** Confirm that mutmut and pytest support 3.14 when their licence checks are recorded. Ask which Python
version the pilot repository uses.

**Why (your words, TBD):** _add your reason here._

**Agreed by.** astha.malviya, 2 December 2026. To be reviewed with James Maguire at the Sprint 1 review.

---

## Dxx: Environment and packaging tool (S1-02)

**Context.** The Python project needs a virtual environment, dependency management and reproducible installs, both on
the developer's machine and in CI.

**Criteria.** Explainability; reproducible installs (lock file); CI speed; acceptable to Version 1; licence.

| Criterion | uv | pip and venv | Poetry |
|---|---|---|---|
| Explainability | 3 | 3 | 2 |
| Lock file | 3 (built in) | 1 (needs an extra tool) | 3 |
| CI speed | 3 | 2 | 1 |
| Acceptable to Version 1 | TBD (to check) | 3 (comes with Python) | TBD |
| Licence | 3 (MIT or Apache 2.0) | 3 (MIT) | 3 (MIT) |
| **Total (excluding the TBD row)** | **12** | 9 | 9 |

**Decision.** uv, which also installs the chosen Python version. If Version 1 restricts uv, fall back to pip and venv
with a new decision.

**Why the others were rejected.**
- pip and venv: no lock file without an extra tool, and slower in CI. Kept as the fallback.
- Poetry: slowest in CI, and has its own concepts to learn and explain.

**Why (your words, TBD):** _add your reason here._

**Agreed by.** astha.malviya, 2 December 2026. To be reviewed with James Maguire at the Sprint 1 review.

---

## Dxx: Python build backend (S1-02)

**Context.** uv needs a build backend to install the `archviewer` package from `python/src/archviewer`, and the
backend is also what will provide the `archviewer scan` command (S1-09).

**Criteria.** Licence; fit with uv and the `src/` layout; amount of setup to explain; maturity.

| Criterion | uv_build | hatchling | setuptools |
|---|---|---|---|
| Licence | 3 (MIT or Apache 2.0) | 3 (MIT) | 3 (MIT) |
| Fit with uv and the `src/` layout | 3 (expects it by default) | 3 | 2 (more setup) |
| Setup to explain | 3 (minimal) | 2 | 1 |
| Maturity | 2 (newer) | 3 | 3 |
| **Total** | **11** | **11** | 9 |

**Decision.** uv_build.

**Why the others were rejected.**
- hatchling: scores the same overall and is more mature, but it is a second tool to learn and explain alongside uv.
  Kept as the fallback if uv_build cannot do something we need.
- setuptools: the most setup to write and explain.

**Why (your words, TBD):** _add your reason here. hatchling scored the same, so your reason is what decides it._

**Agreed by.** astha.malviya, 3 December 2026. To be reviewed with James Maguire at the Sprint 1 review.

---

## Dxx: CI checks beyond the quality gates (S1-18, relates to the CI quality-gate strategy above)

**Context.**
- The quality-gate strategy (C1) already runs the tests with the coverage and mutation gates on every pull request.
- This decision covers the other checks CI runs.
- On 15 December 2026, James agreed that normal checks on GitHub are fine. The repository is public, so required status checks, unlimited Actions minutes, secret scanning and CodeQL are free.
- NFR7 needs every dependency's licence checked. NFR4 means code goes nowhere except GitHub and the approved Claude Code setup.

**Criteria.** Enforces NFR7 automatically; security evidence; setup cost in Sprint 1; time added to CI; explainability at review.

| Criterion | A gates only | B gates plus code hygiene | B+ B plus GitHub's built-in security | C B+ plus bandit |
|---|---|---|---|---|
| Enforces NFR7 automatically | 1 | 3 | 3 | 3 |
| Security evidence | 1 | 2 | 3 | 3 |
| Setup cost | 3 | 2 | 2 | 1 |
| Time added to CI | 3 | 3 | 2 (CodeQL runs as a separate job) | 2 |
| Explainability | 3 | 3 | 3 | 2 (repeats ruff's rules) |
| **Total** | 11 | 13 | **13** | 11 |

**Decision.** B+. On every pull request, alongside the C1 gates, these run as required checks:
- **ruff** (MIT): linting and a format check.
- **mypy** (MIT): type checking.
- **pip-licenses** (MIT): fails the build if any dependency's licence is not on an allowlist.
- **pip-audit** (Apache 2.0): fails the build on dependencies with known vulnerabilities.

These GitHub features are switched on in the repository settings:
- **Dependabot** alerts and version updates.
- **Secret scanning** with push protection.
- **CodeQL** default setup.

B+ ties with B on points. B+ was chosen because its extra security evidence costs only about 30 minutes of settings.

**Licence flags.**
- **CodeQL** is not open source. It is free for public repositories under GitHub's CodeQL terms. It runs on GitHub, so nothing is added to our code, but check it with Version 1 alongside elkjs and axe-core.
- Dependabot and secret scanning are GitHub services, so there is nothing to install.
- Each tool's licence is confirmed again when it is added, using pip-licenses itself.

**Why the others were rejected.**
- A: leaves NFR7 and dependency security as manual checks, with no evidence that they ran.
- B: scores the same as B+, but leaves out free security checks that cost almost nothing to switch on.
- C: bandit repeats ruff's security rules (its "S" rules), so it adds a tool to explain for almost no gain.
- **SonarQube** (also considered):
  - SonarQube Cloud sends code to an outside service, which would need Version 1's approval under NFR4.
  - The free self-hosted edition (LGPL-3.0, weak copyleft) needs a server and does not analyse pull requests.
  - Most of its checks overlap with ruff, radon and coverage.py.
  - Revisit if Version 1 already runs a SonarQube server.

**Follow-ups.**
- Get Version 1's approved licence list for the pip-licenses allowlist. Until then, allow MIT, BSD, Apache 2.0, ISC and PSF.
- The ruff rule set and how strict mypy should be are smaller choices, brought when S1-18 is built.
- The viewer gets the TypeScript equivalents (linting, a licence check and `npm audit`) in Sprint 2.
- Check with James that he is happy for the repository to be public, given what CLAUDE.md says about people and Version 1.

**Why (your words, TBD):** _add your reason here._

**Agreed by.** astha.malviya, 15 December 2026. To be reviewed with James Maguire at the Sprint 1 review.

---

## Dxx: Scope when the pilot repository is TypeScript (relates to D04, FR1, FR2; scope change)

**Context.**
- On 18 December 2026, the pilot repository proposed for D04 was inventoried locally. Only its manifest, CI and configuration files were read; no source code was read.
- It is a TypeScript web application of about 380 files, with **no Python**.
- Its CI produces no coverage or complexity reports.
- FR1 (Python scanner) is a Must. FR2 (TypeScript scanner) is a Should, and the cut line removes it last.
- With only FR1, pilot engineers would have nothing of their own code to look at, so the KPIs could not be measured on it.

**Criteria.** Keeps the proposal's Must items; value to the pilot and the KPIs; schedule risk; follows the agreed cut
order (FR10, FR8, FR9, FR6, FR2); how much it depends on others before work can continue.

| Criterion | A ask for a Python pilot repository | B keep this repository, promote FR2 to Must | C make TypeScript the Must, Python the Should |
|---|---|---|---|
| Keeps the Must items | 3 | 3 | 1 (rewrites FR1) |
| Pilot and KPI value | 2 (depends on what is found) | 3 | 3 |
| Schedule risk | 3 | 2 (about 30 to 45 h more in Sprint 2) | 3 |
| Follows the cut order | 3 (no cut needed) | 3 (cuts FR10, FR8, FR9 first) | 1 (demotes FR1, which is never cut) |
| Depends on others | 1 (a new repository and approval, over the holiday) | 2 (James agrees the change) | 1 (proposal rewrite agreed with James) |
| **Total** | 12 | **13** | 9 |

**Decision.** B.
- FR2 becomes a Must for the pilot. FR1 stays a Must.
- Sprint 1 is unchanged: the Python scanner is built and checked on our own code and sample repositories.
- The TypeScript scanner is built in Sprint 2.
- To pay for it, FR10, FR8 and FR9 are cut, in the agreed order. The FR9 refresh button stays, because the proposal says it is enough for the pilot.
- FR6 and the stretch items are kept only if we are ahead.
- NFR1 already covers this case: 20 Python modules plus 10 TypeScript modules are hand-checked.

**Why the others were rejected.**
- A: no change to the plan, but it waits on finding and approving another repository over the holiday. A repository found that way may not be one the pilot engineers know.
- C: it changes an agreed Must, and we would lose the Python scanner that lets the viewer run on its own code (K27).

**Follow-ups.**
- **D05:** how to parse TypeScript (for example ts-morph, MIT, or the TypeScript compiler API, Apache 2.0). Bring the options at the start of Sprint 2.
- If the TypeScript scanner is written in TypeScript, NFR6 still applies to it (80% coverage, 70% mutation). That needs a TypeScript mutation tool (for example Stryker, Apache 2.0), which is part of D05.
- The scanner must resolve `tsconfig` path aliases, or NFR1 fails.
- **FR5 on this repository:** with no CI reports, every box would show "unknown". In Sprint 3, decide whether to generate coverage locally (for example `@vitest/coverage-v8`, MIT) and how to measure TypeScript complexity (radon is Python only).
- Get written confirmation from James that this is the D04 repository before the pilot. Until then it is read only on my own machine, and nothing from it goes into this public repository.

**Why (your words, TBD):** _add your reason here._

**Agreed by.** astha.malviya, 18 December 2026. **Scope change: James Maguire to agree**, then log it in section 9 of the evidence tracker.

---

## Draft scope change row (for section 9 of the evidence tracker)

| Date | Change | Reason | Effect on the plan | Agreed by |
|---|---|---|---|---|
| 18 Dec 2026 | FR2 (TypeScript scanner) promoted from Should to Must; FR10, FR8 and FR9 (live reload) cut, keeping the refresh button | The pilot repository (D04) is TypeScript with no Python, so FR1 alone cannot support the pilot or the KPIs | About 30 to 45 h added to Sprint 2; Sprint 1 unchanged; FR6 kept only if ahead | astha.malviya; **James Maguire: TBD** |

---

## Dxx: Coverage measurement and the coverage gate (S1-03, relates to the CI quality-gate strategy and D09)

**Context.**
- NFR6 needs line coverage of 80% or higher on the scanner, model and layering code, enforced as a CI gate.
- The C1 decision runs the gate on every pull request.
- FR5 will later read the coverage.py reports that projects produce.
- NFR4 means no code or metrics leave the machine, apart from GitHub itself.

**Criteria.** Licence and number of dependencies; explainability; fit with FR5; the same check locally and in CI; NFR4.

| Criterion | A pytest-cov plugin | B coverage.py directly | C hosted service (Codecov, Coveralls) |
|---|---|---|---|
| Licence and dependencies | 2 (pytest-cov MIT plus coverage.py Apache 2.0) | 3 (coverage.py only, Apache 2.0) | 1 (third-party action and service) |
| Explainability | 2 (the plugin hides the steps) | 3 | 2 |
| Fit with FR5 | 2 | 3 (we work with the same reports FR5 reads) | 1 |
| Same locally and in CI | 3 | 3 | 1 |
| NFR4 | 3 | 3 | 1 (sends metrics outside) |
| **Total** | 12 | **14** | 6 |

**Decision.** B: coverage.py, run as `coverage run -m pytest`, then `coverage report`. Settings live in
`python/pyproject.toml`, with `fail_under = 80`. Three smaller choices were made with it:
- **Scope for now:** the whole `archviewer` package. It is narrowed to `archviewer.model`, `scanner` and `layering` (as C1 says) in S1-04, once `model` exists. Until then those packages do not exist, and coverage.py fails with "no data".
- **Line coverage only,** to match NFR6's wording. *Correction to the options given:* I said branch data could still be collected and shown. But in coverage.py, switching on branch measurement changes the one total that `fail_under` checks into a combined line-and-branch figure. So branch measurement stays off. The mutation gate (70%) catches the weak tests that branch coverage would point to.
- **GitHub Actions pinned to full commit SHAs,** with the version tag in a comment. Dependabot keeps them up to date (configured in S1-18).

**Why the others were rejected.**
- A: one more dependency, and the plugin hides what coverage.py does, which we need to understand for FR5.
- C: the gate would only exist online, and it sends metrics to an outside service (NFR4).
- Tag pinning (for example `@v4`): it trusts that the tag is never moved to different code, which is a known supply-chain attack.

**Why (your words, TBD):** _add your reason here._

**Agreed by.** astha.malviya, 18 December 2026. To be reviewed with James Maguire at the Sprint 1 review.

---

## Licence checks (for the evidence tracker)

The licences below were read from each installed package's own metadata (`METADATA` in `python/.venv`) on 15 December 2026. Indirect dependencies are included.

| Package | Version | Why we have it | Licence | Permissive? | Notes |
|---|---|---|---|---|---|
| pytest | 9.2.0 | Test runner (dev only) | MIT | Yes | Runs on Python 3.14, which answers the Python version follow-up for pytest |
| pluggy | 1.7.0 | Needed by pytest | MIT | Yes | |
| iniconfig | 2.3.1 | Needed by pytest | MIT | Yes | |
| packaging | 26.4 | Needed by pytest | Apache-2.0 OR BSD-2-Clause | Yes | |
| Pygments | 2.21.0 | Needed by pytest | BSD-2-Clause | Yes | |
| uv_build | 0.13.x | Build backend (build time only) | MIT OR Apache-2.0 | Yes | Not installed in `.venv`, so not read from metadata: confirm on PyPI |
| coverage | 7.18.0 | Coverage measurement and the 80% gate (dev only, S1-03) | Apache-2.0 | Yes | Read from `METADATA` on 21 December 2026. Lists Python 3.14 support; no dependencies of its own. Ships a `NOTICE.txt`, which matters only if we redistribute it (we don't) |

GitHub Actions used by the CI workflow (S1-03). These run on GitHub's machines, not in our package, but NFR7 still applies. Licences read from the GitHub API (`/repos/<owner>/<repo>/license`) on 18 December 2026. Each action is pinned to a full commit SHA.

| Action | Version | Commit SHA | Why we have it | Licence | Permissive? |
|---|---|---|---|---|---|
| actions/checkout | v7.0.1 | `3d3c42e5aac5ba805825da76410c181273ba90b1` | Checks out the repository | MIT | Yes |
| astral-sh/setup-uv | v10.4.2 | `36300bab3f61b84e19f32b6bd26b7897f3c7e951` | Installs uv | MIT | Yes |
| actions/upload-artifact | v7.0.2 | `cf430e030ddbb5b0abf93d22962f4752f3646cd9` | Uploads the coverage reports | MIT | Yes |

The SHAs were looked up through the GitHub API by Claude. Check them with `git ls-remote` before the first commit (see the S1-03 notes).

From S1-18 onwards, pip-licenses checks this automatically in CI.

---

## Draft quality-control evidence (for section 4 of the evidence tracker, K25)

| Date | What was checked | How | Result | What it shows |
|---|---|---|---|---|
| 21 Dec 2026 | The 80% line coverage gate (NFR6) | A throwaway pull request added an untested module (`_gate_check.py`), so total coverage fell to 20% | CI went red at the "Coverage gate" step; the coverage reports still uploaded. The pull request was closed without merging | This was a deliberate test, not a real defect caught: it proves the gate blocks a drop below 80% before code can merge |
| 18 Dec 2026 | Claude's advice on branch coverage | While writing the config, Claude re-checked how coverage.py's `fail_under` treats branch data and flagged its own mistake to me | The advice was wrong: with branch measurement on, the gated total becomes a combined line-and-branch figure, not line coverage | A reviewed AI claim corrected before it reached the code; branch measurement is off (see the coverage gate decision) |

---

## Draft AI use log row (for section 8 of the evidence tracker)

| Task | What Claude produced | Accepted, changed or rejected | How it was checked |
|---|---|---|---|
| First task: repository layout, JSON model, CI gates, C4 diagrams, runtime topology | Options with trade-offs and recommendations for five decisions; an example model; draft Mermaid C4 context and container diagrams; licence flags for elkjs and axe-core | All five recommendations accepted (A1, B1, C1, D1, E1). Open questions still to answer (see below) | Reviewed by me against the kickoff prompt. Not yet checked against `docs/proposal.md`, which was missing. To be reviewed with James at the Sprint 1 review |
| Meeting deck for the catch-up with James | A python-pptx script that builds an 18-slide deck with speaker notes | Accepted. I built and used it | Checked by a script for text overflow and for notes on every slide; I reviewed it before the meeting. No visual render check |
| Analysis of the 15 December catch-up transcript | A summary of what was agreed, risks (pilot language), and KPI options A to C | Accepted. I chose KPI option A (keep the 10 questions and the trust rating, add James's survey) | I compared it with my own memory of the meeting |
| Follow-up email to James | A draft email with eight questions about the ticker app | Changed: I corrected the holiday plan (I'm working, with only 5 days off) and confirmed the survey. Claude corrected its own engineer count (2 or 3) to match the proposal (4 to 6) | Read by me before sending |
| CI checks beyond the quality gates | Options A, B, B+ and C with licences and costs; SonarQube assessed when I asked about it | I rejected SonarQube and chose B+ | Licences and free-tier limits to be confirmed when each tool is added |
| Inventory of the pilot repository, and the scope decision | A count of files by type, plus a summary of the manifest, CI and configuration files (no source code was read; `.env` files were skipped); options A to C for handling a TypeScript pilot repository | I chose B (FR2 becomes a Must; FR10, FR8 and FR9 cut) | The inventory ran on my own machine only. The scope change is still to be agreed with James |
| S1-03: CI workflow and the 80% coverage gate | Options for four choices (coverage tool, gate scope, line or branch, pinning actions); the coverage settings in `pyproject.toml`; `.github/workflows/ci.yml` with SHA-pinned actions; licence look-ups for the actions | All four recommendations accepted. Claude corrected its own claim that branch data could be shown while the gate stays line-only (it would change the gated total), so branch measurement is off | SHAs checked by me with `git ls-remote` against GitHub. Coverage 7.18.0 licence read from its `METADATA`. Gate run locally (100%), then in CI: green on the S1-03 pull request, red on a throwaway pull request at 20% (screenshots kept) |

---

## Open questions (not yet decided)

1. **CI host:** GitHub Actions, or Version 1's CI? *Answered on 15 December 2026: James agreed that normal checks on GitHub (GitHub Actions) are fine. The repository is public.*
2. **NFR1 ground truth for the pilot repository (D04):** may it be committed here, or must it stay outside?
3. **What a "component" is:** a directory, or a grouping defined by the layering policy?
4. **elkjs licence (D07):** EPL-2.0 is weak copyleft. Check it with Version 1 before D07 is decided; dagre (MIT) is the
   alternative.
5. **@axe-core/playwright licence (NFR3):** MPL-2.0 is weak copyleft. Check it with Version 1 at the same time.
6. **Missing docs:** add `proposal.md`, `decision-log.md` and `evidence-tracker.md`, so these drafts can be checked
   against the proposal and moved into the log.
