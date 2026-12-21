# Sprint 1 plan (weeks 1 to 2)

Status: draft, started 2 December 2026. Fields marked **TBD** are still to be filled in by you.

## Sprint goal (G1, chosen 2 December 2026)

> By the end of week 2, `archviewer scan` turns a Python repository into a schema-valid JSON model that finds every
> static import in our sample repositories. CI blocks any change that drops coverage below 80% or the mutation score
> below 70%.

**Why G1 (your words, TBD):** _add your reason here._

**Option not chosen:** G2, "Lay the foundations for measuring the KPIs: the week 2 baseline is captured, the layering
rules are agreed with James, and a gated scanner produces a valid model of our sample repositories." Your own items
U1 to U3 stay in the sprint and are tracked, but are not part of the goal.

## Dates and capacity

| Field | Value |
|---|---|
| Week 1 start date | **TBD** |
| Sprint end date | **TBD** |
| Capacity (hours across both weeks) | **TBD** |
| Planned leave | **TBD** |
| Sprint review with James | **TBD** |
| Update to Vino | **TBD** |

## Work items

Estimates are in hours. Expected = (best + 4 × likely + worst) ÷ 6. They include your time to read and understand
every line. Actuals are filled in at the sprint end, for the estimate comparison and re-forecast (K15).

| ID | Item | Best | Likely | Worst | Expected | Actual | Status | Notes |
|---|---|---|---|---|---|---|---|---|
| S1-01 | Move the first-task decisions into the log; record licence checks for the Sprint 1 tools | 1 | 2 | 4 | 2.2 | | Blocked | Needs the three docs files |
| S1-02 | Python project skeleton: `pyproject.toml`, package layout, one passing test | 2 | 3 | 6 | 3.3 | | Done (15 Dec) | Decisions: Python version, environment tool, build backend. Licences recorded. Add your actual hours |
| S1-03 | CI workflow: tests and the 80% coverage gate | 2 | 4 | 8 | 4.3 | _TBD_ | Done | Git host confirmed on 15 Dec: GitHub Actions, public repository. Decisions taken 18 Dec (coverage.py, whole package for now, line only, SHA-pinned actions). Gate proved on 21 Dec: green on the S1-03 pull request, red on a throwaway pull request at 20% (closed, not merged). Gate scope narrows in S1-04 |
| S1-04 | Model schema version 1, example, and a `model` package to load, validate and write it | 4 | 6 | 10 | 6.3 | | To do | Decision: validation approach |
| S1-05 | Mutation gate: mutmut config, a tested score-check script, a CI job | 3 | 6 | 12 | 6.5 | | To do | |
| S1-18 | CI checks (B+): ruff, mypy, pip-licenses gate, pip-audit as required checks; switch on Dependabot, secret scanning with push protection, and CodeQL | 3 | 4 | 7 | 4.3 | | To do | Added 15 Dec (decision: CI checks beyond the gates). Decisions: ruff rule set, mypy strictness |
| S1-06 | Sample repositories with hand-written golden models | 3 | 5 | 8 | 5.2 | | To do | |
| S1-07 | Scanner: find files and create component and module nodes | 3 | 5 | 8 | 5.2 | | To do | |
| S1-08 | Scanner: absolute imports become edges with evidence | 4 | 8 | 14 | 8.3 | | To do | |
| S1-09 | Scanner command line: scan a path into a model file | 1 | 2 | 4 | 2.2 | | To do | |
| S1-10 | Integration tests: scan the samples and compare with the golden models | 2 | 3 | 6 | 3.3 | | To do | Decision: golden-file comparison |
| S1-11 | Scanner: relative imports, star imports, `__init__` files, `TYPE_CHECKING`, standard library versus third-party | 4 | 8 | 16 | 8.7 | | To do | Decision: standard-library classification |
| S1-12 | Dynamic imports recorded as `unresolved` | 1 | 2 | 4 | 2.2 | | To do | |
| S1-13 | C4 diagrams into `docs/architecture/`, plus a sequence diagram for a scan | 1 | 2 | 3 | 2.0 | | To do | |
| S1-14 | Run the scanner on this repository and compare the result with the C4 model (K27) | 1 | 1.5 | 3 | 1.7 | | To do | At sprint end |
| S1-15 | Sprint admin: review, update to Vino, retrospective, actuals, evidence | 2 | 3 | 5 | 3.2 | | To do | |
| | **Core build total** | **37** | **64.5** | **118** | **68.8** | | | Includes S1-18, added 15 Dec (+4.3 h) |
| U1 | Engineer interviews (yours) | 4 | 6 | 10 | 6.3 | | To do | Suggested estimate: please re-estimate |
| U2 | 10-question baseline: design and run (yours) | 4 | 6 | 10 | 6.3 | | To do | Suggested estimate: please re-estimate |
| U3 | Agree the layering rules with James (yours) | 1 | 2 | 4 | 2.2 | | To do | Suggested estimate: please re-estimate |
| | **Sprint total** | **46** | **78.5** | **142** | **83.6** | | | Standard deviation about 4 hours, assuming independent items (optimistic) |
| S1-16 | *Stretch:* class and member nodes, so edges can target symbols | 3 | 5 | 10 | 5.5 | | Stretch | Suggested move to Sprint 2 |
| S1-17 | *Stretch:* scan speed on a generated 500-module repository (NFR2) | 1 | 2 | 4 | 2.2 | | Stretch | Suggested move to Sprint 2 |

If capacity is below the sprint total, items are cut from the bottom of the core list upwards, and the cut is agreed
with James and logged in section 9 of the evidence tracker (S6).

## Decisions expected this sprint

Options are brought when each item is reached.

- Python version (S1-02)
- Environment and packaging tool (S1-02)
- Linter or formatter, if any (S1-02): *decided 15 Dec as part of B+ (ruff); its rule set is decided in S1-18*
- ruff rule set and mypy strictness (S1-18)
- Schema validation approach (S1-04)
- Golden-file comparison (S1-10)
- Standard library versus third-party classification (S1-11)

## Risks

| Risk | Effect | Response |
|---|---|---|
| Christmas falls in Sprints 2 and 3 if week 1 began on 30 November | The Must items, due at the end of week 6, land in the holidays | Confirm dates and leave; raise with James now |
| Capacity may be below about 79 hours | Sprint goal missed | Cut from the bottom of the core list; agree with James |
| The proposal, decision log and evidence tracker are not in the repository | Plan not checked against the agreed specification | Add the docs; re-check this plan |
| ~~The Git host (personal GitHub) is not confirmed as Version 1's approved host~~ | ~~NFR4 breach; S1-03 cannot be finished~~ | Closed 15 Dec: James agreed GitHub is fine |
| The repository is public | Internal details (people's names, Version 1 setup, pilot material) could be published | Confirm with James that public is fine; keep transcripts, ticker app details, engineer names and baseline results out of the repository |
| ~~The pilot repository (James's ticker app) may not be Python~~ | ~~S1-07 to S1-12 (about 35 h) and the sprint goal G1 may change; FR1 and FR2 scope may change~~ | Closed 18 Dec: it is TypeScript. Decision B: Sprint 1 and G1 unchanged; FR2 becomes a Must in Sprint 2; FR10, FR8 and FR9 cut. James to agree (section 9) |
| The TypeScript scanner (FR2) is now on the critical path in Sprint 2 | Sprint 2 grows by about 30 to 45 h; the viewer drill-down (FR3) could slip | Bring D05 options at the start of Sprint 2; re-forecast from Sprint 1 velocity; warn early if the Musts are at risk |
| The pilot repository's CI produces no coverage or complexity reports | FR5 shows "unknown" everywhere on it | Decide in Sprint 3 how to generate the reports locally |
| mutmut 3 setup in CI is untested by us | S1-05 overruns | Worst case of 12 hours already allowed |
