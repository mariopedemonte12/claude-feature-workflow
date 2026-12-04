<!-- Omit any section that has no content. Do not leave empty sections. -->
# Specification: <Feature name>

| Field | Value |
| --- | --- |
| Status | Draft · Approved (YYYY-MM-DD) · Evolving (Hybrid) |
| Workflow | SDD · Hybrid (EVO has no specification) |
| Criticality | Critical · Standard (decided by the programmer) |
| Version | 1 |
| Area under exploration (Hybrid) | … |

This specification is the current reading of the intent record, not a closed contract (`knowledge/specification-guide.md` §What a specification is). Where it and the record diverge, the record wins and the divergence is a question.

**Source:** `intent.md`, consolidated intent version <n>, statements up to S-<n>.

## Intent

Why this feature exists and what outcome it produces (2–5 sentences).

## Reach of the intent

For each broad statement in the request: the searches run (`knowledge/edge-cases.md` §Before code, step 1) and the places found so far.

| Statement (quoted, with its source: original request or S-n) | Search | Places found so far |
| --- | --- | --- |

## Functional requirements

| ID | Requirement | Status | Source |
| --- | --- | --- | --- |
| FR-1 | The system shall … | Confirmed | programmer, YYYY-MM-DD |

## Non-functional requirements

| ID | Requirement (measurable) | Status | Source |
| --- | --- | --- | --- |

## Constraints

| ID | Constraint | Origin (why it is external) |
| --- | --- | --- |

## Invariants

| ID | Must always hold |
| --- | --- |

## Acceptance criteria

SDD and Hybrid: see `protocols/documents.md` §A requirement that is its own criterion.

| ID | Given / When / Then | Covers |
| --- | --- | --- |
| AC-1 | Given … when … then … | FR-1 |

## Open questions

| ID | Question | Asked by | Blocking? | Status (Pending · Answered · Deferred) | Answer (programmer's words, date) |
| --- | --- | --- | --- | --- | --- |

## Hypotheses (Hybrid area)

| ID | Statement | Status (Hypothesis · Under exploration · Confirmed · Rejected) | Evidence |
| --- | --- | --- | --- |

## Outside the intent

| Item | Drawn by (programmer, with their words and date · agent's reading, to confirm) |
| --- | --- |

## Discoveries

Found after this specification was written, in any phase. Each one goes to the programmer.

| ID | Found by, phase | What (evidence) | Relation to the intent (covered by the programmer's words, with the quote and S-ID · implied by the intent · outside what was stated · contradicts) | Programmer's decision (S-n), date |
| --- | --- | --- | --- | --- |

## Change log

| Version | Date | Type (Added · Clarified · Modified · Replaced · Retired) | IDs | Rationale | Approved by |
| --- | --- | --- | --- | --- | --- |
