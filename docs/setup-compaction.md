# Compaction setup on a new computer

The context windows this workflow is run with, and how to set them up. Updated 2026-12-04.

## Values

| Where | Auto-compact window | Set by |
| --- | --- | --- |
| Your own sessions | 300000 | `~/.claude/settings.json` (step 3) |
| `feature-deep` agent (specification, planning, critique, audits) | 300000 | `agents/feature-deep.md`, installed in step 2 |
| `feature-implementer` agent (implementation, testing, verification and the rest) | 200000 | `agents/feature-implementer.md`, installed in step 2 |
| Built-in agent types (`Explore`, `general-purpose`) | no limit of their own | follow the session |

The window is not the trigger: Claude Code compacts below it, keeping a buffer (33k was observed).

## Steps

1. **Claude Code 2.1.296 or later** (`claude --version`). Older versions are not documented to honor the agents' window.
2. **Install with the script**, which copies the skills and both agents into `~/.claude/`:

   ```bash
   git clone https://github.com/mariopedemonte12/claude-feature-workflow.git
   cd claude-feature-workflow
   ./install.sh          # add --force to replace an earlier install
   ```

   Prefer this over the plugin: whether a plugin install honors the agents' window has not been verified.
3. **Settings.** Merge these keys into `~/.claude/settings.json`, keeping what is already there:

   ```json
   {
     "model": "sonnet",
     "autoCompactWindow": 300000,
     "modelSettings": {
       "claude-sonnet-5-5": { "autoCompactWindow": 300000 }
     }
   }
   ```

   A window saved for a model (by `/autocompact`) takes precedence over the top-level key, including `"auto"`,
   so set the entry of each model you want at this value. If `CLAUDE_CODE_AUTO_COMPACT_WINDOW` is set in the
   environment, it takes precedence over both.
4. **Compact Instructions.** Paste the block of
   [`skills/feature/protocols/compaction.md`](../skills/feature/protocols/compaction.md) §Compact Instructions into
   `~/.claude/CLAUDE.md`. It asks the summary to keep file reads.
5. **State hook.** Add the `SessionStart` hook shown in the [README](../README.md#cost-settings), §Cost settings,
   to the same `settings.json`.
6. **Check.** Start a new session and run `/context`: it shows the window of the session. `/agents` should list
   `feature-deep` and `feature-implementer`.

## Why these values

Measured in one synthetic task (details and limits: [`cost-estimates.md`](cost-estimates.md) §Compaction window
experiment):

| Window | Cost per run, USD | Seconds | Compactions |
| --- | --- | --- | --- |
| 100k | 2.41 | 336 | 5 to 6 |
| 200k | 2.36 | 240 | 1 to 2 |
| 400k | 2.63 | 185 | 0 |

200k was the cheapest and a larger window was faster. **300k was chosen as a trade of price for time and was not
measured.** 400k has only two runs, and the test used main sessions, not subagents.
