# Documents

## Compact SDD documents

For the specification, the testing plan, the implementation report and the validation report of an SDD feature, Hybrid included. No requirement, case, decision or risk is left out to make a document shorter. Their lengths are recommendations (§Length is a recommendation).

### Length is a recommendation

For the specification, implementation plan, testing plan and reports of an SDD feature (final report included), Hybrid too, the lengths (`SKILL.md` §6, *Size budgets are targets, never cuts*) are recommendations.

- **Completeness and quality come first:** nothing is left out, shortened or made harder to understand to meet a length. Going over a length is not a defect or a finding.
- **A longer document can stay whole.** Moving a part to a linked file is optional, when it helps the reader; link it from where it belongs. Say the document's size at the next gate.

### Reports state the current result

`implementation-report.md` and `validation-report.md` say where the feature stands now.

- **After a later round** (a fix, a re-run), update the affected lines in place. Each superseded result becomes one line: what it was, the round, and where its detail is. No new section for a round.
- **Before removing detail,** check that it is in a review file or a linked appendix (`reports/<report name>-appendix.md`); when it is only in the report, move it to the appendix. The report itself always keeps what did not run and why, the commits and changes listed as unreviewed (`protocols/review-cycle.md` §Round cap), deviations, known limitations, and open defects and risks.
- **Passing output is not pasted:** give the command, the exit status, the counts and what it did not check, and link the full output when it was saved. For a failure or a violation, paste the lines needed to understand the failure.

### Cases state shared parts once

- **Shared setups.** When two or more cases need the same input or setup, or expect the same result, write that part once in the *Shared setups* table of `testing-plan.md`, with an ID (G-n). A row may fill either column or both. Each case that uses it cites the ID in the cell and adds only what is its own. Each case keeps its own row, ID and every column.
- **A case never overrides a shared part:** it may cite at most one shared setup and one shared expected result, from the same row or two, and its full setup and expected result are those plus its own text. A case that differs from the shared part does not use it; it states its own in full.
- **Unused:** A shared part that no case cites any more is marked retired, and its ID is not reused.
- **Dependencies:** what a shared part depends on goes in the Depends on column of every case that cites it, so that a changed decision still finds them (`roles/test-designer.md` §Decisions that cases depend on).
- **Cite, in the specification and the testing plan:** a cell cites a requirement, criterion, decision or shared part by its ID instead of repeating its text. An ID never replaces a concrete input or expected value: those stay written in the case, or in its shared part.

### A requirement that is its own criterion

- A separate acceptance criterion is not written when it would only restate one functional requirement: it adds no condition, input, scenario or expected result, and the requirement itself states the condition and the observable result. End that requirement's text with *(testable as written)*.
- A criterion that adds anything stays, and negative and error criteria are still written. When in doubt, keep the criterion.
- **A marked requirement counts as an acceptance criterion, under its own ID,** wherever acceptance criteria are counted: cases and traceability, end-to-end scenarios (when it is user-facing), validation status, the final report and the completion checklist. "Every AC" includes it.
- **An approved spec** is not rewritten to apply this. Merging a criterion into its requirement in an approved spec is a spec change like any other. IDs are never reused or renumbered; a retired AC keeps its ID.
