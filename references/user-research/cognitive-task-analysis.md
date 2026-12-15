# Applied Cognitive Task Analysis (ACTA)

## Core Concept
A task list shows what people do; ACTA elicits what skilled operators notice, infer, and decide while doing it. Produce a compact table linking difficult steps to observable cues, judgment, action, novice errors, and escalation. Use the table for training, interface design, or an agent workflow. Do not treat one person's recollection as a universal rule.

## Applicable Scenarios
✅ **Best for**
- A repeatable expert task is being handed to a novice, a different team, or an agent.
- A written procedure exists, but it does not say how to recognize an exception, when a test is credible, or when to stop.
- Two competent people keep disagreeing on whether the same evidence is enough to proceed.

⚠️ **When NOT to use**
- The question is simply which dependency precedes another: use Critical Path or a task breakdown.
- There is no real case, observed work, or access to a knowledgeable practitioner: draft hypotheses only; do not call them elicited expert knowledge.
- The goal is a new customer's motivation rather than expert judgment: use JTBD or the research plan.
- An active emergency needs action now: apply the authorized incident workflow first; study the task after stabilization.

## Key Steps
1. **Task diagram:** choose one bounded outcome and map the actual major stages (about 3–6 is enough). Ask which stages require the most judgment and why.
2. **Knowledge audit:** ask for a concrete recent case. What cue did the expert notice? What surprised them? What did a novice miss? What alternatives were considered? Separate observations from explanations and record where each item came from.
3. **Scenario exercise:** replay a normal case and at least one misleading or incomplete case. Ask the reviewer to state what they would check next, what they would do, and when they must stop or escalate. Hide the known verdict until the reviewer has answered. Real access or actions still require their own authorization.
4. **Make the table:** give each rule an observable cue, a decision, an allowed action, and a stop condition. Keep the source and confidence visible. If using a single retrospective example without an expert interview, label it a provisional retrospective application, not full ACTA.
5. **Validate and revise:** compare a second reviewer’s evidence and decision against known results; disagreements reveal missing rules or alternate explanations. A correct answer in a replay validates the handoff for those cases only, not production reliability.

## Output Template
```
Task + outcome:
Evidence sources and limits:
Difficult step | Observable cue | Judgment | Allowed action | Stop / escalate | Novice trap
Replay | Reviewer action and evidence | Expected decision | Gap / revision
Unvalidated rules:
```

## Worked Example — Database Acceptance (historical, retrospective)
| Difficult step | Observable cue | Action / decision rule | Novice trap |
| --- | --- | --- | --- |
| Qualify version evidence | Baseline tests pass, but repair is uncommitted or reports cite different commits | Keep release pending; obtain a fixed candidate and evidence tied to that revision | A plausible patch or old successful run is not evidence for the new candidate |
| Judge concurrency | Eight SQLite WAL writers start concurrently, only three writes succeed, five return busy | Concurrency case fails; keep the release blocked pending repair and same-candidate regression | The final event exists, but does not prove all required writes or provenances were retained |
| Judge clean startup | PostgreSQL migration and seed commands exit zero, critical tables are empty and the SQL-only service exits | Startup gate fails; preserve logs and check the normal empty-database initialization path | Zero exit statuses on setup steps are not proof the service became ready |
| Escalate an unavailable gate | No approved test environment or no same-version evidence | Mark blocked/unverified, report the exact prerequisite, do not merge or invent a pass | Missing evidence is not automatically a code defect, nor a test pass |

A blind replay classified two observed failures separately from evidence missing for an uncommitted or inaccessible candidate. Define independence up front: for this release gate it means a separate reviewer reproduces checks in an isolated environment; matching the candidate revision does not establish independence. This replay did not run database tests.

This example condenses historical logs, not interview notes. Do not infer that the current Weaver candidate has the same results.

## Failure Modes
- Interview drifts into idealized process → use a recent case or work sample, and distinguish observed and reported signals.
- Hindsight fragments become rules → replay with evidence available at the time and include a misleading near-match.
- Good cues become mandatory automation everywhere → specify exceptions, the person who can override, and where no action is authorized.
- Agreement is mistaken for impact → record which cases were tested; test other practitioners and conditions before generalizing.

## Evidence Strength
The original ACTA paper reports practitioner-oriented usability and usefulness evaluation. That supports structured knowledge elicitation, not a general claim that a rule sheet makes agents or operators reliable. Retrospective artifacts and a small replay are weaker evidence than multiple practitioner interviews plus observation.

## Source
[Militello & Hutton (1998), Applied Cognitive Task Analysis](https://doi.org/10.1080/001401398186108). The case-replay extension also draws on [Klein, Calderwood & MacGregor (1989), Critical Decision Method](https://doi.org/10.1109/21.31053). Admission: Build — decomposition describes work steps; this method elicits difficult judgment within them.
