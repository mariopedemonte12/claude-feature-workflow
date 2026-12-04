# Anti-pattern registry

Format and process: `skills/feature/protocols/anti-pattern-registry.md`.

### AP-001 · Restated copy of a workflow rule
- **Status:** Active · since 2026-11-25 (workflow-learnings, workflow-learnings/D-003)
- **Scope:** skills/**, README.md, docs/** (except docs/features/** and docs/master-prompt.md)
- **Smell:** a file outside a rule's single source restates the rule's conditions, values or consequences (verbatim or paraphrased) instead of pointing to the source (`<file>` §Section).
- **Why it hurts here:** a fix made in one copy leaves the others disagreeing; in the last run, fix rounds introduced Majors in copies they did not touch.
- **Instead:** point to the source: `protocols/review-cycle.md` §R2 · The cycle. A mention may name the rule or an event it covers (for hard stops: only next to a pointer to `protocols/gates.md` §Hard stops, or to the bare `protocols/gates.md` with no section; a pointer to another section of `gates.md` does not count; "next to" means in the same paragraph, table cell or list item, within 60 characters), never its conditions or values. A nuance the source lacks is merged into the source.
- **Example:** ✗ `a new critic, within the feature's cap of 3 critic rounds` · ✓ `a new critic, within the round cap (protocols/review-cycle.md §R2 · The cycle, Stop when)`
- **Detection:** automated · `scripts/rule_copies.py` with the rules, sources and fingerprints of `scripts/rule_copies.json` (checks "rule copies (skills)" and "rule copies tests")
- **Enforced by:** check on skills/** · proven on 206cadc (the copies of the review-cap, review-level and hard-stop rules at that commit fail the check; the consolidated tree passes). README.md and docs/** are enforced by review only until they are consolidated (the default scan of the script still reports their copies). Review also covers paraphrased copies the fingerprints miss: for each rule a diff touches, the critic runs the concept searches recorded in that rule's `searches` and reads each hit; a hit that restates the rule is a finding, and a missing fingerprint for it is a candidate to extend `rule_copies.json`.
- **Seen:** earlier runs of the feature workflow on this repository (fix rounds introduced Majors in desynchronized copies) · workflow-learnings 2026-11-25 (duplication map of the repository analyst) · experiment-fixes 2026-11-27 (critic, R1-5)

### AP-002 · Test code copied between test files
- **Status:** Active · since 2026-11-27 (experiment-fixes, experiment-fixes/D-005 gate, S-002)
- **Scope:** scripts/test_*.py
- **Smell:** a new test file repeats test methods or helpers that another test file already has.
- **Why it hurts here:** a change to how a check works has to be made in each copy.
- **Instead:** put the shared methods in a mixin and the shared helpers in `scripts/inc1_support.py`, as `ParaphraseChecks` and `source` are, and import or inherit them.
- **Example:** ✗ the paraphrase test methods written again in each file with a `Restatements` class · ✓ `class Restatements(ParaphraseChecks, SkillsCopy)`
- **Detection:** manual · test methods or helpers of a new or changed test file that match another file's
- **Enforced by:** review
- **Seen:** experiment-fixes 2026-11-27 (critic, R1-7; increment 2, R1-5) · experiment-fixes 2026-12-02 (critic, increment 3, R1-2). Widened to helpers 2026-12-04 (experiment-fixes, S-006)
