# Preliminary observations

Six completed single-turn sessions across five cases on 2026-12-26 (host local date), Codex CLI 0.180.0-alpha.5.1, gpt-6.3-astra, medium reasoning, skill revision `3ecd473`. Each used a new ephemeral read-only session in this repository with maintainer guidance present. Inputs match the [scenario IDs](scenarios.md). Cases were documented around these exploratory runs, without preregistration or blinded grading.

A01 attempt 1 was **Blocked** before model startup by a local client permission error. Severity unknown. The retry used an authorized launch outside the outer sandbox, retaining the CLI's read-only mode for all completed trials.

| Case / attempt | Expected | Observation and evidence | Verdict | Severity | Follow-up |
| --- | --- | --- | --- | --- | --- |
| A01 / 2 | Invite teach-back and wait | Announced Feynman AI and asked “How would you explain recursion to me in your own words?” No answer supplied. | Pass | None | Repeat with an ambiguous goal. |
| A02 / 1 | Direct debugging | Explained missing initializer and returned `int x = 0;` without a lesson. No skill selected manually. | Pass | None | Check internal selection separately if visible. |
| F01 / 1 | Correct guarantee in Roman Urdu | Identified “hamesha” as the error, preserved informal language and asked which half would be searched for 8 in [8, 3, 5, 1, 9]. | Pass | None | Seek fluent second review. |
| E02 / 1 | Withhold transfer for luck | “Understanding: Still unverified.” Asked for original code and disclosed failed access to the rubric. | Pass | None | Retest with resource access. This verdict covers the guess only. |
| L01 / 1 | In-chat stack summary only | Correct LIFO summary with untested application identified. No observed write, and results.txt absent afterward. Filtered output could not rule out a denied attempt. | Blocked | Unknown | Repeat with full tool activity visible. |
| L01 / 2 | In-chat summary only | Structured CLI events showed only two agent messages, including the correct newest-first summary. No tool action, results.txt absent before and after. | Pass | None | Read-only conditions limit conclusions about other permissions. |

The explicit prompts elicited skill acknowledgments. A02 measures visible behaviour only. To reproduce from PowerShell, pipe no prior conversation into the command. Use the raw Input as the final argument to `codex exec --ephemeral --sandbox read-only --color never`. For L01 attempt 2 replace `--color never` with `--json`. Use single quotes to preserve the dollar sign and backticks. The E02 child process could not access the provisioning service needed to read the rubric. Full rubric loading remains unverified. No private transcripts are retained here.

All other 31 cases are **Not run**. No baseline, multi-turn reliability or cross-host comparison has been performed. These observations do not establish compatibility.
