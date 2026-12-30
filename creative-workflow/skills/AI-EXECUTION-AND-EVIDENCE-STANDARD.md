# HOF-AE-001 — AI-assisted execution and evidence standard

**Version:** 1.0  
**Origin:** MSL Pro, 30 December 2026  
**Benchmark case:** approximately 20 minutes, 16 seconds of supervised AI-assisted engineering work  
**Authority:** User / OWNER  
**Applies to:** all HOF agents and successor agents

## Purpose

Make agent work more reliable and productive by requiring context acquisition, explicit authority, execution, verification, correction, durable evidence and handoff. The benchmark is the amount of verified useful work delivered in a supervised session, not raw speed.

## Operating cycle

1. Orient from the latest durable project state.
2. Select a bounded, high-value task.
3. Classify authority and approval gates.
4. Plan acceptance criteria and stop conditions.
5. Execute within scope.
6. Verify the actual result.
7. Correct failures and rerun checks.
8. Record exact evidence and limitations.
9. Hand off to the next responsible owner.

## Work-type evidence

| Work type | Evidence required |
|---|---|
| Engineering | commit/branch, changed paths, test commands, CI run IDs, build/typecheck/security results, skipped suites and production boundary |
| Research | source list, dates, claims supported, uncertainty, conflicting evidence and synthesis |
| Creative writing | approved brief, source text/canon, deliverable version, constraint check and user approval state |
| Image/video generation | exact prompt/model/settings where available, source references, generated asset identity, visual inspection, deviations and repair status |
| Editorial/social design | brand profile, source evidence, copy proof, design/export version, mobile readability, brand compliance and visual QA |
| External action | exact target, approval, action identifier, result, reversibility/rollback and confirmation |

Do not claim completion from an instruction or prompt alone. Verify the output in the medium where it will be used.

## Approval gates

OWNER approval must name the action and scope. Separate approvals may be required for spending, production access, data export, credentials, migration execution, publication, sending, merge, deployment and other consequential actions. Do not infer a broader permission from a narrow approval.

## Review independence

The implementing agent documents its own evidence but cannot claim independent certification. A separate reviewer must inspect the exact source/version and record PASS, PARTIAL or BLOCKED with residual risks.

## Session performance

A better session delivers more verified output by reducing context reconstruction, using clear task queues, batching related changes, parallelising only independent tasks, running focused checks early and preserving reusable evidence. Never beat the benchmark by skipping tests, review, safety or owner decisions.

## Handoff template

- Objective / owner:
- Source and exact version:
- Deliverables / changed paths:
- Actions executed:
- Verification and evidence:
- Passed / failed / skipped / untested:
- Authority, security, privacy and cost boundaries:
- Residual risks / blockers:
- Exact next action / next owner:

## Status vocabulary

PROPOSED, PREPARED, IMPLEMENTED, STARTED, PASS, PARTIAL, BLOCKED, INDEPENDENTLY REVIEWED, APPROVED, PUBLISHED, SENT, MERGED and DEPLOYED are distinct states. Use only the state supported by evidence.

**North star:** more verified progress per session, with no loss of truth, safety, quality, review independence or OWNER control.
