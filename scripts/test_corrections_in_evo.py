import unittest

from inc1_support import ParaphraseChecks, SectionRule, SkillsCopy, flat, new_rules_recorded, section, source

EVO = "skills/feature/workflows/evo.md"
TITLE = "Corrections that leave the request"
POINTER = "§Corrections that leave the request"
NEW_RULES = ("OC-1",)


class Corrections(SectionRule):
    SOURCE = EVO
    TITLE = TITLE

    def test_c17_every_correction_option_states_what_it_changes_outside_the_request(self):
        self.assert_rule_says("Every correction offered or built after a discovery or a finding",
                              "follows this section", "Every option of a correction states",
                           "what it changes outside the request (files and behavior), or nothing",
                           "relation to the intent (protocols/decisions.md rule 9)")

    def test_c18_a_record_only_option_is_always_shown_even_after_a_rejection(self):
        self.assert_rule_says("An option that only records or documents the problem is always shown",
                           "the same option as stopping and as accepting a known limitation",
                              "If it was rejected before, it is shown again with the reason it was rejected",
                              "a recommendation for it that was not taken is not repeated (protocols/decisions.md rule 8)")

    def test_c19_no_recommendation_rests_on_an_unprobed_claim(self):
        self.assert_rule_says("A security or behavior claim that was not probed is labeled Unknown (not probed)",
                              "protocols/decisions.md rule 4",
                           "No recommendation rests on it: probe first",
                           "If it cannot be probed")

    def test_c20_a_chained_correction_offers_the_earlier_decision_again(self):
        self.assert_rule_says("needed only because of an earlier correction or decision of this feature",
                              "offers that earlier decision again", "the smallest option", "stopping",
                           "every change outside the request so far")

    def test_c26_the_approach_and_increment_decisions_do_not_start_a_chain(self):
        self.assert_rule_says("other than its decisions on the approach and the increments")

    def test_c21_an_independent_correction_is_not_a_chain(self):
        self.assert_rule_says("A correction is part of a chain when it is needed only because of an earlier correction "
                              "or decision of this feature, other than its decisions on the approach and the "
                              "increments: it would not be needed without it")

    def test_c22_with_the_gate_off_the_programmers_decision_stays_in_force(self):
        self.assert_rule_says("With the gate off", "protocols/gates.md §When a gate is off",
                           "A decision the programmer made stays in force until the programmer changes it")

    def test_c23_the_increment_steps_point_to_the_rule(self):
        steps = source(EVO, "Phase 3: Increments")
        for start, end in (("8. Discoveries.", "9. Test and review."), ("10. ⛔ Increment gate", "11. Evolve.")):
            with self.subTest(step=start):
                self.assertIn(POINTER, steps[steps.index(start):steps.index(end)])

    def test_c24_the_places_that_build_a_correction_without_asking_point_to_the_rule(self):
        places = (("skills/feature/protocols/review-cycle.md", "Automatic fixes are visible"),
                  ("skills/feature/protocols/gates.md", "Profiles"),
                  ("skills/feature/protocols/executor.md", "EVO as executor"))
        for relative, title in places:
            with self.subTest(file=relative):
                text = flat(section(relative, title))
                if title != "EVO as executor":
                    self.assertIn("in EVO", text)
                self.assertIn("workflows/evo.md " + POINTER, text)


NewRulesRecorded = new_rules_recorded(NEW_RULES, 3)


class Restatements(ParaphraseChecks, SkillsCopy):
    PARAPHRASES = {
        "OC-1": ["List what it changes outside the request.",
                 "An option that only documents it is always shown.",
                 "No recommendation may rest on an unprobed claim.",
                 "It is needed only because of an earlier correction.",
                 "Offer the earlier decision again."],
    }


if __name__ == "__main__":
    unittest.main()
