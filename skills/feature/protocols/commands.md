# Running Commands

For whoever runs commands: a subagent, a `role` session, an executor. A command's output stays in the context of whoever ran it and is paid again at every later call. In the measured run the prompt cache lasted 5 minutes: the first call after a longer pause wrote the context again, at 1.25 times the input price, instead of reading it at 0.1 times.

## Long commands

For a command you expect to take 4 minutes or more (a full test suite, a build, a mutation run):

1. Run it in the background (`run_in_background: true` where the harness offers it), with its output in a log file (§Output and files) and a time limit (`timeout`, or the command's own option), so that a hung command ends.
2. Start a second background command as a timer, `sleep 255`, and wait with the harness's tool for waiting on notifications (`Yield` in Claude Code). The first of the two to end wakes you. No foreground `sleep` and no polling loop.
3. When the timer wakes you and the command is still running, read the end of the log, start a new timer and wait again. The checks are 4 to 4.5 minutes apart, so that the cache does not expire. When the command ends first, stop the timer that is still running (`TaskStop` in Claude Code), so that it does not wake you again.
4. After 12 checks (about 50 minutes), stop checking: start one last timer that ends just after the time limit, wait, and accept one cache rewrite.
5. Judge a finished command by its exit status and its log. One that its time limit ended, that is still running after the limit (stop it), or whose result you did not read is reported as failed or not run, never as passed.

**Without a tool to wait on notifications,** run the command in the foreground, with its time limit inside the harness's limit for a foreground command, and accept the cache rewrite. A command that does not fit is split, or reported as not run. Whether a subagent that ends its turn while its command runs is woken again was not observed.

**What was observed,** once each, waiting with `Yield`: in a `sonnet` subagent, a 60-second background timer woke it while a 150-second command was still running, and the command's completion woke it again; in a main session, a 255-second timer woke it while a command of a few minutes more was still running, and a completion woke it during the next wait. **Not observed:** whether the cache stays warm through these waits, a subagent waiting 4 minutes or more, other models, a command that needs more than two checks. **The 12 is an estimate:** at 90k of context, one check reads about 9k weighted tokens and one rewrite costs about 112k. Weighted tokens of a run with a long command, with and without the checks, would measure both.

## Output and files

- Send a command's full output to a log file outside the repository (your scratchpad or a temporary folder) unless it is short; evidence the feature keeps goes where its role file says. Keep the exit status: redirect the output instead of piping the command into a filter: `<command> > <log> 2>&1; echo "exit $?"; tail -n 30 <log>`.
- Print a bounded summary: the exit status, the totals, and the last or the filtered lines. About 50 lines is a first look, not a cap: read more when the question needs it.
- Read a failure from the log, by pattern or line range. Do not run the command again to see output that is already on disk.
- Read the parts of a file that your task needs. Do not reprint a whole file you have already read: after an edit or a compaction, read again only the sections the next step needs. Where a protocol names what to read again after a compaction (`SKILL.md` §3), do that.
- Never drop a check or its evidence to save output (`SKILL.md` §1.8).
