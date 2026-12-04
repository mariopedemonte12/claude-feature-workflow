import unittest

from inc1_support import (FEATURE, Containing, ParaphraseChecks, SkillsCopy, feature_text, flat, new_rules_recorded,
                          section, source)

SKILL = "skills/feature/SKILL.md"
HANDOFF = "skills/feature/protocols/context-handoff.md"
COMMANDS = "skills/feature/protocols/commands.md"
REUSE_SECTION = "4. Roles, agent types and models"
NEW_RULES = ("LC-1", "OL-1", "CC-1", "NT-1")
NOTES_ROLES = ("implementer", "tester", "test-designer", "spec-writer")


class LongCommands(Containing):
    def setUp(self):
        self.text = source(COMMANDS, "Long commands")

    def test_c2_background_with_a_log_checked_between_4_and_4_and_a_half_minutes(self):
        self.assert_all_in(self.text, ("you expect to take 4 minutes or more", "in the background",
                                       "its output in a log file", "sleep 255", "No foreground sleep and no polling loop",
                                       "The checks are 4 to 4.5 minutes apart"))

    def test_c3_checks_stop_and_one_rewrite_is_accepted(self):
        self.assert_all_in(self.text, ("After 12 checks (about 50 minutes), stop checking",
                                       "one last timer that ends just after the time limit",
                                       "accept one cache rewrite"))

    def test_c2_the_leftover_timer_is_stopped(self):
        self.assertIn("When the command ends first, stop the timer that is still running", self.text)

    def test_c4_a_hung_command_ends_and_is_never_passed(self):
        self.assert_all_in(self.text, ("and a time limit",
                                       "is reported as failed or not run, never as passed"))

    def test_c1_only_the_probe_is_claimed_and_the_fallback_is_stated(self):
        self.assert_all_in(self.text, ("Without a tool to wait on notifications", "run the command in the foreground",
                                       "was not observed", "once each", "in a sonnet subagent",
                                       "a 150-second command", "in a main session, a 255-second timer",
                                       "Not observed: whether the cache stays warm",
                                       "a subagent waiting 4 minutes or more"))

    def test_c14_the_check_limit_is_an_estimate_with_its_measure(self):
        self.assert_all_in(self.text, ("The 12 is an estimate", "would measure both"))


class OutputAndFiles(Containing):
    def setUp(self):
        self.text = source(COMMANDS, "Output and files")

    def test_c5_full_log_on_disk_and_a_bounded_summary(self):
        self.assert_all_in(self.text, ("full output to a log file", "Keep the exit status", "Print a bounded summary",
                                       "Read a failure from the log, by pattern or line range",
                                       "Do not run the command again to see output", "Never drop a check or its evidence"))

    def test_c6_only_the_needed_section_is_read_again(self):
        self.assert_all_in(self.text, ("Do not reprint a whole file you have already read",
                                       "after an edit or a compaction, read again only the sections",
                                       "do that"))

    def test_every_session_that_runs_commands_is_pointed_here(self):
        for relative in ("SKILL.md", "roles/implementer.md", "roles/tester.md", "protocols/executor.md"):
            with self.subTest(file=relative):
                self.assertIn("protocols/commands.md", feature_text(relative))

    def test_the_executor_and_its_critic_brief_are_each_pointed_here(self):
        executor = "skills/feature/protocols/executor.md"
        self.assertRegex(source(executor, "EVO as executor"),
                         r"Each increment.*as protocols/commands\.md says\..*Fixes:")
        self.assertIn("Commands: run them and read their output as <skill dir>/protocols/commands.md says.",
                      source(executor, "The critic"))

    def test_waiting_with_sleep_is_forbidden_only_for_agents(self):
        for relative in ("SKILL.md", "protocols/multi-feature.md"):
            with self.subTest(file=relative):
                text = feature_text(relative)
                self.assertIn("Never wait for an agent with sleep", text)
                self.assertNotIn("Never wait with sleep", text)


class RelayNotes(Containing):
    def setUp(self):
        self.text = source(HANDOFF, "Relay")

    def test_c7_long_lived_agents_write_notes_before_returning(self):
        self.assert_all_in(self.text, ("writes its notes at the end of each task, before it returns",
                                       "A session the programmer runs (an executor, a role session) writes none"))
        for role in NOTES_ROLES:
            with self.subTest(role=role):
                self.assertIn("before you return, in every task",
                              feature_text(f"roles/{role}.md"))

    def test_c7_role_files_ask_for_notes_only_from_launched_agents(self):
        condition = r"When an orchestrator or a phase runner launched you, update your relay notes"
        for role in NOTES_ROLES:
            with self.subTest(role=role):
                text = feature_text(f"roles/{role}.md")
                self.assertRegex(text, condition)
                self.assertEqual(text.count("update your relay notes"), 1)

    def test_c7_the_brief_carries_the_notes_path_and_the_role_files_use_it(self):
        self.assertIn("Relay notes: <absolute path, protocols/context-handoff.md §Relay>",
                      source(SKILL, REUSE_SECTION))
        for role in NOTES_ROLES:
            with self.subTest(role=role):
                self.assertIn("at the path your brief gives", feature_text(f"roles/{role}.md"))

    def test_c8_a_relay_with_notes_does_not_resume_the_outgoing_agent(self):
        self.assertIn("A relay therefore never resumes the outgoing agent when its notes exist", self.text)

    def test_c9_older_notes_hold_up_to_their_head_and_later_work_is_read(self):
        self.assert_all_in(self.text, ("they hold up to the HEAD and date of their first line",
                                       "treats what the interrupted task left as unverified",
                                       "It reads the uncommitted changes too",
                                       "diff HEAD", "untracked files"))

    def test_c10_without_notes_the_earlier_behavior_applies(self):
        self.assert_all_in(self.text, ("No notes (another role, or no task of this role has finished)",
                                       "resumes the outgoing agent for one turn",
                                       "returns the notes instead, and the orchestrator writes them",
                                       "writes the notes from the agent's last reports and says so"))


class ColdCache(Containing):
    def setUp(self):
        self.text = source(SKILL, REUSE_SECTION)

    def test_c11_a_cold_large_agent_relays_a_non_point_task(self):
        self.assert_all_in(self.text, ("the task is not a point follow-up and the agent's cache is cold",
                                       "idle for more than 5 minutes", "usage is 60k or more",
                                       "were written at the end of its latest task",
                                       "a point follow-up at or below its model's cap"))

    def test_c12_the_resume_list_agrees_with_the_cold_threshold(self):
        self.assertIn("while its usage is under 100k and the cold-cache case of item 2 does not apply", self.text)

    def test_c13_unknown_usage_idle_time_or_older_notes_do_not_apply_it(self):
        self.assertIn("When the usage or the idle time is unknown, or the notes are older than that task, "
                      "this case does not apply", self.text)
        self.assertIn("with the time it arrived", self.text)
        self.assertIn("with the time each usage was reported", feature_text("templates/state.md"))

    def test_c13_whether_notes_are_of_the_latest_task_can_be_checked(self):
        self.assert_all_in(self.text, ("later than the time that task was sent", "without that time, treat them as older",
                                       "and the time its latest task was sent"))
        self.assertIn("the time each latest task was sent", feature_text("templates/state.md"))
        self.assertIn("date and time with offset", source(HANDOFF, "Relay"))

    def test_c14_the_threshold_is_a_hypothesis_from_an_estimate_with_its_measure(self):
        self.assert_all_in(self.text, ("The 60k of a cold cache is also a hypothesis",
                                       "an estimate of about 35k to 61k", "would measure it"))


class TestingPlanSize(unittest.TestCase):
    def test_c15_the_testing_plan_has_a_target_that_is_never_a_cut(self):
        text = flat((FEATURE / "SKILL.md").read_text(encoding="utf-8"))
        self.assertRegex(text, r"(?i)size budgets are targets, never cuts.{0,600}the testing plan \d+")
        self.assertIn("Size: a target, never a cut", feature_text("templates/testing-plan.md"))


NewRulesRecorded = new_rules_recorded(NEW_RULES, 3)


class Restatements(ParaphraseChecks, SkillsCopy):
    PARAPHRASES = {
        "LC-1": ["Check it every 4 to 4.5 minutes.",
                 "Start a timer with sleep 240.",
                 "Give up after 12 checks.",
                 "Use no foreground sleep.",
                 "Commands that take 4 minutes or more go to the background.",
                 "It is reported as not run or failed, never as passed."],
        "OL-1": ["Keep the full log on disk.",
                 "About 80 lines is a first look.",
                 "Never rerun the command to see output.",
                 "Do not reprint whole files.",
                 "Redirect the output instead of piping it."],
        "CC-1": ["Replace an agent idle for more than five minutes.",
                 "When its cache is cold with a large context, replace it.",
                 "Relay from 60k when the cache is cold.",
                 "The 60k of a cold cache is a guess.",
                 "The break-even sits near 35k."],
        "NT-1": ["It writes notes at the end of every task.",
                 "A relay never resumes the old agent.",
                 "The notes hold up to the HEAD and date they name.",
                 "A session you open (an executor, a role session) writes no notes."],
    }


if __name__ == "__main__":
    unittest.main()
