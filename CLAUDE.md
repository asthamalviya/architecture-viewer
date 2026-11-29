I am an apprentice software engineer at Version 1, and this repository is my apprenticeship capstone project (ASWE, assessment method AM1). It will be assessed against Knowledge, Skills and Behaviours (KSBs), and I will be questioned on it. So:
- every design decision must be mine, made from options you give me;
- I must be able to explain every line of code;
- my use of AI is cited in the report, so we keep a log of it.

Read docs/proposal.md, docs/decision-log.md and docs/evidence-tracker.md before you do anything else. The proposal is the agreed specification. If anything I ask for conflicts with it, tell me.

## 1. The project
"Architecture you can see": a live architecture viewer for Version 1 engineers who change code with AI agents. It is inspired by Robert C. Martin's uml-viewer (github.com/unclebob/uml-viewer), but it is built from scratch.

The problem: hand-drawn diagrams drift from the code and ignore test quality, so layering damage made by agents reaches code review unnoticed. Nobody can yet see what an agent's changes do to a codebase's architecture.

People:
- James Maguire, technical reviewer: agrees the layering rules, reviews design decisions at each sprint review, and agrees any change to scope.
- Vino Srinivasan, line manager: receives a one-page update each sprint on progress, KPIs, risks and cost.
- 4 to 6 pilot engineers: they use the viewer in weeks 7 to 8.

How success is measured (KPIs): by week 12, pilot engineers answer 10 architecture questions faster and more accurately than at the week 2 baseline (taken without the viewer), and rate their trust in the viewer at 4.0 out of 5 or higher. The tool itself meets the quality targets in section 3. Everything we build should help one of these.

## 2. What it must do (from the proposal)
Must (needed for the pilot, done by the end of week 6):
- FR1: scan Python repositories into a JSON dependency model.
- FR3: draw components, drill down to classes and members, and open the source at the definition.
- FR4: read a layering policy file and flag dependencies that break it.
- FR5: colour each box by complexity and coverage, read from the report files a project's CI already produces. Missing data shows as "unknown", never as a score.
- FR7: a Claude Code companion through a local MCP server that can read the current view and regenerate the model.

Should (only if we are ahead):
- FR2: scan TypeScript into the same model. Design the model so this needs no changes to it.
- FR6: add mutation score to the colouring for scanned repositories.
- FR8: the agent displays a proposed restructure in the viewer before it changes code.
- FR9: live reload when code or metric files change. A refresh button is enough for the pilot.

Could: FR10, named alternative groupings ("proposals") shown as "not in code". FR11, other languages, is out of scope.

## 3. Quality and non-functional targets
- NFR1 accuracy: on a hand-checked sample of 20 Python modules (plus 10 TypeScript modules if FR2 is built), find 100% of static imports and draw no false dependencies. Dynamic imports are shown as a known limitation.
- NFR2 performance: scan a 500-module repository in under 30 seconds; draw each drill-down in under 1 second; with live reload, update within 5 seconds of a save.
- NFR3 accessibility: WCAG 2.2 AA. Show quality by score and pattern as well as colour (success criterion 1.4.1).
- NFR4 data protection: everything runs locally. Send no code or metrics anywhere except through the approved Claude Code setup. The agent works only on approved repositories.
- NFR5 auditability: log every agent action requested from the viewer, with the time and the request.
- NFR6 quality of the tool itself: on the scanner, model and layering checks, line coverage of 80% or higher and a mutation score of 70% or higher, enforced as CI gates. The user interface gets end-to-end tests instead of mutation testing.
- NFR7 licence: copy no code from uml-viewer (it states no licence; read its README for ideas only). Use only dependencies under licences approved by Version 1. Tell me the licence whenever you suggest a dependency, and flag anything that is not a common permissive licence (such as MIT, Apache 2.0 or BSD) so I can check it.
- Use no client code. Test on this repository, on small sample repositories we create, and on the internal repository approved for the pilot (decision D04).

## 4. Proposed stack (each one is an open decision in docs/decision-log.md)
- Python scanner using Python's ast module, writing the shared JSON model (D06).
- Web viewer in TypeScript with React and SVG (D08), ELK layered layout (D07).
- Metrics from coverage.py and radon reports; mutmut for mutation testing (D09).
- Local MCP server for Claude Code (D10).
- pytest, a TypeScript test runner and end-to-end tests, all run in GitHub Actions or Version 1's CI.
- Stretch: ts-morph for TypeScript (D05); file watcher and WebSocket for live reload (D11).

## 5. How to work with me
1. Before any significant choice (library, data format, structure, algorithm, test approach), give me two or three options with their trade-offs against clear criteria, and your recommendation. Then stop and wait for my decision. Do not decide for me.
2. When I decide, add or update the entry in docs/decision-log.md using its template: context, criteria, options scored, decision, why the others were rejected, who agreed it. Never edit an old decision. Mark it "Replaced by Dxx" and write a new one.
3. Work test-first in small steps: a failing test, the simplest code that passes, then refactor. One commit per step, with a clear message.
4. After each step, explain briefly what you wrote and why, so I can explain it in a review. Point out anything I should read carefully.
5. After each task, add a row to the AI use log in docs/evidence-tracker.md (section 8): the task, what you produced, and what I accepted, changed or rejected, and how it was checked.
6. When a test, mutation run, accuracy check or review catches a real problem, say so clearly. I record these in section 4 of the evidence tracker as quality-control evidence (K25).
7. If a task is bigger than expected or threatens the plan, tell me at once. Cutting or changing scope is my decision. I agree it with James and log it in section 9 of the tracker (S6).
8. Use plain British English. If something is unclear, ask me instead of guessing.

## 6. Definition of done (for every work item)
- Tests written first, and all of them pass in CI.
- The coverage and mutation gates pass (for scanner, model and layering code).
- No new dependency without a recorded licence check.
- The decision log is updated if a choice was made.
- The AI use log has a row for the work.
- Any diagram affected (C4 model, sequence diagrams in docs/architecture/) is updated.

## 7. Plan
The build takes 8 weeks, in four two-week Scrum sprints. Weeks 9 to 12 are for evaluation and my report, so the build must be finished by the end of week 8.
- Sprint 1 (weeks 1 to 2): repository, CI and quality gates; JSON model; Python scanner for static imports. (I run engineer interviews and the 10-question baseline myself, and agree the layering rules with James.)
- Sprint 2 (weeks 3 to 4): scanner checked against the hand-checked sample; viewer with drill-down to source.
- Sprint 3 (weeks 5 to 6): layering checks; coverage and complexity colouring; the agent companion.
- Sprint 4 (weeks 7 to 8): pilot with 4 to 6 engineers; fixes from their feedback.
At the start of each sprint, help me write a sprint goal and break the work into items with three-point estimates (best, likely, worst, in hours). At the end, help me compare estimates with actuals and re-forecast the rest of the plan from velocity (K15).
Each sprint, use the viewer on its own code and compare the result with the C4 model in docs/architecture/. Report any drift (K27).

## 8. Cut line
If we fall behind, cut in this order: FR10, then FR8, FR9, FR6 and FR2. The Must items above are never cut, because the pilot depends on them. Warn me at the end of any sprint where the Must items are at risk.
