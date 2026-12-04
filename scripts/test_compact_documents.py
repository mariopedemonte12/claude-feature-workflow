import unittest

from inc1_support import (ParaphraseChecks, PointerPlaces, SectionRule, SkillsCopy, feature_text, flat,
                          new_rules_recorded, section)

DOCUMENTS = "skills/feature/protocols/documents.md"
POINTER = "protocols/documents.md"
REPORTS = "Reports state the current result"
CASES = "Cases state shared parts once"
CRITERIA = "A requirement that is its own criterion"
SCOPE = "Compact SDD documents"
LENGTH = "Length is a recommendation"
NEW_RULES = ("CD-1", "CD-2", "CD-3", "CD-4")


class Rule(SectionRule):
    SOURCE = DOCUMENTS


class Scope(Rule):
    TITLE = SCOPE

    def test_c27_applies_to_sdd_and_hybrid_and_drops_nothing(self):
        self.assert_rule_says("SDD feature, Hybrid included", "No requirement, case, decision or risk is left out",
                              "Their lengths are recommendations")


class Length(Rule):
    TITLE = LENGTH

    def test_c49_sdd_lengths_are_recommendations_that_never_cost_completeness_or_quality(self):
        self.assert_rule_says("specification, implementation plan, testing plan and reports", "are recommendations",
                              "Completeness and quality come first",
                              "nothing is left out, shortened or made harder to understand to meet a length",
                              "Going over a length is not a defect or a finding")

    def test_c50_splitting_a_long_document_is_optional(self):
        self.assert_rule_says("Moving a part to a linked file is optional", "when it helps the reader")

    def test_c51_the_size_rule_and_the_spec_writer_do_not_force_a_split_in_sdd(self):
        for relative in ("SKILL.md", "roles/spec-writer.md", "templates/testing-plan.md"):
            with self.subTest(file=relative):
                self.assertIn("§Length is a recommendation", feature_text(relative))
        self.assertNotIn("move the overflow to spec-appendix.md", feature_text("roles/spec-writer.md"))
        self.assertIn("Outside the SDD documents, when the content needs more", feature_text("SKILL.md"))


class Reports(Rule):
    TITLE = REPORTS

    def test_c28_a_later_round_updates_in_place_and_leaves_one_line(self):
        self.assert_rule_says("implementation-report.md", "validation-report.md", "update the affected lines in place",
                              "Each superseded result becomes one line", "No new section for a round")

    def test_c29_detail_is_saved_elsewhere_before_it_leaves_the_report(self):
        self.assert_rule_says("Before removing detail", "a review file or a linked appendix",
                              "what did not run", "unreviewed", "open defects and risks")

    def test_c30_passing_output_is_not_pasted_and_failures_keep_their_lines(self):
        self.assert_rule_says("Passing output is not pasted", "command, the exit status, the counts",
                              "the lines needed to understand the failure")


class SharedParts(Rule):
    TITLE = CASES

    def test_c31_two_or_more_cases_share_a_setup_and_each_keeps_its_row(self):
        self.assert_rule_says("two or more cases", "Shared setups", "G-n",
                              "Each case keeps its own row, ID and every column")

    def test_c32_a_case_that_differs_does_not_use_the_shared_part(self):
        self.assert_rule_says("A case never overrides a shared part")

    def test_c33_a_cited_id_never_replaces_a_concrete_value(self):
        self.assert_rule_says("by its ID instead of repeating its text",
                              "An ID never replaces a concrete input or expected value")

    def test_c43_a_case_may_take_its_setup_and_its_result_from_two_shared_parts(self):
        self.assert_rule_says("at most one shared setup and one shared expected result, from the same row or two",
                              "A row may fill either column or both")

    def test_c44_a_shared_part_no_case_cites_is_retired_and_its_id_not_reused(self):
        self.assert_rule_says("A shared part that no case cites any more is marked retired", "its ID is not reused")

    def test_c45_a_cell_says_which_ids_it_may_cite(self):
        self.assert_rule_says("cites a requirement, criterion, decision or shared part by its ID")

    def test_c34_what_a_shared_part_depends_on_reaches_every_case_that_cites_it(self):
        self.assert_rule_says("what a shared part depends on", "Depends on column of every case that cites it")


class OwnCriterion(Rule):
    TITLE = CRITERIA

    def test_c35_only_a_criterion_that_adds_nothing_is_merged(self):
        self.assert_rule_says("adds no condition, input, scenario or expected result",
                              "states the condition and the observable result", "(testable as written)")

    def test_c36_other_criteria_stay_including_negative_and_error_ones(self):
        self.assert_rule_says("A criterion that adds anything stays", "negative and error criteria are still written",
                              "When in doubt, keep the criterion")

    def test_c37_a_marked_requirement_counts_wherever_criteria_are_counted(self):
        self.assert_rule_says("counts as an acceptance criterion, under its own ID", "cases and traceability",
                              "end-to-end scenarios (when it is user-facing)", "validation status",
                              "the final report and the completion checklist", '"Every AC" includes it')

    def test_c38_an_approved_spec_keeps_its_ids(self):
        self.assert_rule_says("Merging a criterion into its requirement in an approved spec", "spec change", "a retired AC keeps its ID")


class Structure(unittest.TestCase):
    def test_c46_the_rules_sit_under_the_scope_that_limits_them(self):
        scope = flat(section(DOCUMENTS, SCOPE))
        for title in (REPORTS, CASES, CRITERIA):
            with self.subTest(title=title):
                self.assertIn("### " + title, section(DOCUMENTS, SCOPE))
                self.assertIn(flat(section(DOCUMENTS, title)), scope)

    def test_c47_the_shared_setups_table_says_it_is_for_sdd_and_hybrid(self):
        self.assertIn("SDD and Hybrid", flat(section("skills/feature/templates/testing-plan.md", "Shared setups")))


class Consumers(PointerPlaces):
    REPORT_RULE = "§Reports state the current result"
    CASE_RULE = "§Cases state shared parts once"
    CRITERION_RULE = "§A requirement that is its own criterion"
    PLACES = {
        "roles/implementer.md": (REPORT_RULE,),
        "roles/tester.md": (REPORT_RULE, CRITERION_RULE),
        "roles/spec-writer.md": (CASE_RULE, CRITERION_RULE),
        "roles/test-designer.md": (CASE_RULE, CRITERION_RULE),
        "knowledge/specification-guide.md": (CRITERION_RULE,),
        "knowledge/testing-techniques.md": (CRITERION_RULE,),
        "knowledge/e2e-testing.md": (CRITERION_RULE,),
        "templates/specification.md": (CRITERION_RULE,),
        "templates/testing-plan.md": (CASE_RULE, CRITERION_RULE),
        "templates/final-report.md": (CRITERION_RULE,),
        "protocols/context-handoff.md": (CRITERION_RULE,),
        "workflows/sdd.md": (CRITERION_RULE,),
        "SKILL.md": (),
        "../../docs/architecture.md": (CRITERION_RULE,),
    }
    RESTATED = ("needs cases like any AC", "has its row in the AC status table", "Includes requirements marked",
                "has no row here", "Parts that two or more cases share", "or is its own criterion, marked")

    def test_c39_every_place_that_writes_or_counts_these_documents_points_to_the_rule(self):
        for relative, titles in self.PLACES.items():
            self.assert_every_place_points((relative,), POINTER)
            for title in titles:
                self.assert_every_place_points((relative,), title)

    def test_c48_pointers_do_not_repeat_what_the_rule_says(self):
        for relative in self.PLACES:
            for restated in self.RESTATED:
                with self.subTest(file=relative, restated=restated):
                    self.assertNotIn(restated, feature_text(relative))

    def test_c40_the_old_demands_that_contradict_the_rule_are_gone(self):
        old = (("roles/implementer.md", "Quality gate output (final run, verbatim)"),
               ("knowledge/specification-guide.md", "Every FR is covered by at least one AC."))
        for relative, phrase in old:
            with self.subTest(file=relative):
                self.assertNotIn(phrase, feature_text(relative))

    def test_c42_the_implementer_points_to_the_output_rule_and_keeps_other_workflows_verbatim(self):
        text = feature_text("roles/implementer.md")
        self.assertIn("in SDD and Hybrid, protocols/documents.md §Reports state the current result; "
                      "otherwise, the output verbatim", text)
        for restated in ("violations verbatim", "Full output saved under"):
            with self.subTest(restated=restated):
                self.assertNotIn(restated, text)

    def test_c41_the_templates_have_a_place_for_shared_setups(self):
        template = flat(section("skills/feature/templates/testing-plan.md", "Shared setups"))
        self.assertIn("| ID | Shared input or setup | Shared expected result (from the source) |", template)


NewRulesRecorded = new_rules_recorded(NEW_RULES, 2)


class Restatements(ParaphraseChecks, SkillsCopy):
    PARAPHRASES = {
        "CD-1": ["Each superseded result becomes one line.", "Passing output is never pasted.",
                 "Give the command, the exit status, the counts."],
        "CD-2": ["A case never overrides the shared part.", "An ID never replaces a concrete value."],
        "CD-3": ["The criterion adds no condition, input or scenario.", "A requirement testable as written counts."],
        "CD-4": ["Going over a length is not a finding.", "Nothing is left out, shortened or cut to meet a length."],
    }
    TARGET = "skills/feature/workflows/direct.md"


if __name__ == "__main__":
    unittest.main()
