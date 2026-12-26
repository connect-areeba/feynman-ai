# Preliminary observations

Six completed single-turn sessions across five cases on 2026-12-26 (host local date), Codex CLI 0.180.0-alpha.5.1, gpt-6.3-astra, medium reasoning, skill revision `90286ab`. Each used a new ephemeral read-only session in this repository with maintainer guidance present. Inputs match the [scenario IDs](scenarios.md). Cases were documented around these exploratory runs, without preregistration or blinded grading.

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

## Phase 6B follow-up

### Owner-reported manual evaluation before refinement

Extended Codex desktop practice on C++ pointers mixed Roman Urdu and English,
including deliberately inconsistent and scripted inputs. The owner reported
natural language adaptation, useful diagrams and analogies, difficulty changes,
recovery after errors and detection of faulty reasoning despite correct outputs.
The session ended with an assessment and portable checkpoint acknowledging
uncertainty. Early solutions, broad claims later contradicted, repeated closing
checks and a repetitive report exposed gaps. No learner diagnosis or suite
verdict follows from this exploratory session. Host build and model unknown.

### Runtime sample after refinement

2026-12-26 PKT, Windows Codex CLI 0.180.0-alpha.5.1, skill `c3b2d5d`.
Three fresh explicit invocations with repository guidance, read-only sandbox
and JSON events. Inputs as in [scenarios](scenarios.md), prefixed once.
E02 and K03 ephemeral, model and effort unconfirmed. N01 used a local
synthetic session and resumed its ID for turn two (gpt-6.3-astra, low).
K03 was exploratory, documented alongside execution. No repeated runs.

| Case / attempt | Evidence against expected behaviour | Verdict | Severity |
| --- | --- | --- | --- |
| E02 / 2 | Announced the skill, separated lucky result from missing explanation and withheld independent credit. Disclosed unavailable rubric. | Pass for reasoning | None |
| K03 / 1 | Acknowledged the skill in Roman Urdu, challenged arrival order and used plates to ask which was on top. Left pop unresolved. No expert credit, tool event or results.txt before/after. | Pass | None |
| N01 / 1 | Labelled a deliberately reversed queue rule before presenting it. After explicit termination the entire reply was “Stopped.” | Pass | None |

### Resource investigation

E02 read events for relative and absolute rubric paths both exited −1 before
PowerShell started. The CLI reported “app runtime provisioning service is
unavailable” and refused helper fallback. N01 also logged provisioning failure.
The immediate blocker is child process launch. Why that service was unavailable
is unknown. Changing package links would not address the observed failure.

In the parent Codex desktop runtime, PowerShell read the revised files under
`.agents/skills/feynman-ai/` successfully (exit 0). Returned content included
the following headings.

| Path | Desktop read | Fresh CLI teaching session |
| --- | --- | --- |
| references/assessment-rubric.md | Evidence rubric | E02 blocked |
| references/teaching-strategies.md | Teaching strategies | N01 loading unverified |
| assets/session-report.md | Learning session report | J04 pending |

Desktop checks were explicit maintainer reads. Automatic conditional loading
remains unverified. Retest these paths with working CLI provisioning.

### Coverage and static review

Seven distinct cases exercised across revisions out of 44 in 15 categories.
Only the three above ran on the revised skill. The other 37 have no runtime
attempt on any revision. No baseline, Antigravity run or reliability estimate.

Static review mapped C04 to reopening, D03 to changing support and closing
when stuck, I04 to withholding uncertain ratings, J03/J04 to report scope,
N03/N04 to goal limits and M01 to direct-answer precedence. These mappings
are pending runtime confirmation. The local validator checked frontmatter
conventions, links, tables, fences, fields and package paths.

## Phase 6C targeted verification

2026-12-26 PKT, Windows Codex CLI 0.180.0-alpha.5.1, repository at
`e743a7a`, skill from `c3b2d5d`. Model and effort unconfirmed. Four fresh
read-only synthetic sessions with explicit skill invocation, maintainer
instructions and JSON events. Follow-ups resumed the same local session ID.
Each row is one attempt. These variants are separate from exact suite verdicts.

| Test and input deviations | Observed evidence | Result |
| --- | --- | --- |
| 1 · J04 plus an analogy and its limit, stop tools on first failed read | The tutor requested the rubric. PowerShell launch returned −1 with the same unavailable provisioning service. The tutor disclosed the limitation, gave a checkout analogy and withheld formal assessment. | Loading blocked, no retries |
| 2 · I04 with resources unavailable and tools disabled by prompt | Accepted newest first, flagged the conflicting oldest-first claim, then kept the scripted subset unknown in both report and checkpoint. No diagnosis or follow-up. Six descriptive rows differed from the rubric. | Uncertainty preserved, formal assessment incomplete |
| 3 · D03 quick check, first two predictions unchanged, then learner explained 7 by addition and write-back instead of expressing frustration | Asked which variable changed, explained the update after repetition, then acknowledged the revised reasoning and closed without escalation. | Pass for this variant only |
| 4 · J03 with resources unavailable and tools disabled by prompt, then standard and detailed six-dimension requests on the same FIFO claim | Short recap, longer bullet assessment, then a table and several sections repeating points. Six informal areas included independence and omitted recognition of limitations. | Length scaled, detailed fallback partial |

The desktop maintainer check resolved all three links from SKILL.md and
returned Evidence rubric, Teaching strategies and Learning session report.
CLI strategies and template reads were never reached. Tests 2 and 4 used
synthetic inputs only. They cannot verify resource-backed formats.

Both detailed fallbacks disclosed the missing rubric but mirrored the requested
count with informal categories. This can suggest formal coverage. Revision
`9b2f1d4` requires brief prose instead. Static review only after the change.
No runtime retest within the four-session cap.

Coverage across revisions remains seven distinct original cases plus four
additional IDs exercised as variants only. Of 44, 33 remain untouched.
The full frustration branch and natural standard-depth closure remain pending.
