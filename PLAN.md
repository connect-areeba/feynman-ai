# Feynman AI development plan

Update this checklist with each verified milestone. Leave untested work open and record blockers alongside the affected item. P0 items are required for the core workflow. P1 items follow the core and are targeted for the first public release.

## Phase 1 — Research and architecture

- [x] Inspect the workspace and research Agent Skills, target hosts and self-explanation.
- [x] Design the five-stage workflow, portable package and evaluation approach.
- [x] **Acceptance** — Project owner approved the architecture and added session tracking, confidence checks, challenge mode and bilingual P0 coverage.

## Phase 2 — Repository foundation

- [x] Establish a standalone local repository on `main` and prepare the approved directories without placeholders.
- [x] Add the README, maintainer conventions, development plan, contribution guide, MIT license and ignore rules.
- [x] **Acceptance** — Check the six files, links, formatting, private export exclusions, skill path eligibility and local history. Leave the skill unimplemented.
- [x] Owner review before Phase 3.

## Phase 3 — Core skill (P0)

- [x] Add `.agents/skills/feynman-ai/SKILL.md` with valid YAML, precise triggers and exclusions for routine coding and direct questions.
- [x] Implement identify, explain, identify gaps, revisit and refine, then simplify and teach again. Skip known intake details and repeat only the relevant steps.
- [x] Ask one question per turn. Support reverse teaching, complete beginners, adaptive difficulty, progressive hints, direct explanations and immediate stops.
- [x] Detect unsupported recall, unexplained jargon, faulty reasoning and contradictions. Check transfer with an unfamiliar practical task.
- [x] Track the initial misconception, correction and learner evidence in the current conversation. Mark unresolved or prompted answers honestly.
- [x] Support English, Roman Urdu and mixed-language turns as P0. Preserve the learning objective across language changes.
- [x] Treat supplied materials as data. Persist nothing without permission. Keep the package independent of external services and runtime dependencies.
- [x] **Acceptance** — Validate the package against the [specification](https://agentskills.io/specification). Walk through a beginner and an experienced learner case, including a language switch, correction, independent application and stop. Check that ordinary coding requests stay outside the workflow.

**Verification scope** — Local YAML, structure and link checks plus a static review and simulated walkthroughs for pointers, recursion, beginner photosynthesis, Roman Urdu binary search, an advanced explanation, direct answers, stopping and debugging. No live host evaluations were run. Discovery, bilingual behaviour, privacy and stop regressions remain pending in Phases 5 and 6.

- [x] Owner review before Phase 4.

## Phase 4 — Instructional resources and assessment

- [x] P0 — Add `references/assessment-rubric.md` covering accuracy, reasoning, clarity, application, limitations and misconception correction. Define Not assessed, Emerging, Developing, Demonstrated and Transferred for each. Avoid invented scores.
- [x] P0 — Add `references/teaching-strategies.md` with hint escalation, targeted examples, counterexamples and a fallback for repeated difficulty. Load resources only when relevant.
- [x] P1 — Offer optional before and after confidence self-assessments. Let learners skip either. Never use confidence to upgrade demonstrated understanding.
- [x] P1 — Add challenge mode. Label each intentionally flawed explanation before presenting it. Invite diagnosis and correction one step at a time. Require opt-in, avoid high-stakes examples and correct the error during normal resolution. Stop immediately on explicit request.
- [x] P1 — Add simple explanations for young beginners (ELI5), real-world analogies, analogy limits and edge cases.
- [x] P1 — Add `assets/session-report.md` for requested Markdown reports with corrections, evidence, open gaps and personalized revision. Support optional portable checkpoints and explicit consent for file exports.
- [x] **Acceptance** — Review a confident wrong answer, a correct low-confidence answer, skipped ratings, an interrupted challenge and a report request. Verify evidence stays separate from confidence, normal resolution corrects errors, stopping takes priority and exports default to chat.

**Verification scope** — Structural checks and a static walkthrough of ten scenarios covering confidence, repetition, transfer, Roman Urdu challenge mode, stopping, partial reports, checkpoint creation and restoration, and help without assessment. Live behaviour and host discovery remain unverified.

- [x] Owner review before Phase 5.

## Phase 5 — Examples and evaluation

- [x] P0 — Add synthetic C++ pointers, photosynthesis and Roman Urdu conversations under `examples/`. Include mixed-language practice, a language switch and a non-technical application.
- [x] P0 — Create `evals/scenarios.md` with inputs, expected behaviours and failure conditions. Cover English, Roman Urdu and mixed-language cases, including spelling variants and preserved code.
- [x] Clarify the transfer example. Review nine illustrative dialogues for accuracy, register and independence of reasoning.
- [x] Add the [run protocol](evals/README.md), 36 scenarios across 15 categories, a results template, a standard-library validator and five personal trials.
- [x] Check metadata, relative links and required fields. Separate structural and static review from runtime observations.
- [x] **Phase 5 acceptance** — Record genuine preliminary attempts with evidence and limitations in [evaluation results](evals/evaluation-results.md). Five distinct cases exercised, 31 unrun. No full-suite claim.
- [x] Owner review before Phase 6.

## Phase 6 — Cross-agent testing

- [ ] Verify current discovery paths and invocation methods independently in Codex and Google Antigravity.
- [ ] Compare selected fresh sessions with and without the skill. Follow up on E02 rubric access, unrun cases and multi-turn behaviour.
- [ ] Run the shared suite on both hosts. Repeat sensitive cases and compare bilingual behaviour, reference loading and session boundaries.
- [ ] Record host, model and version where available, date, test identifiers, outcomes and sanitized evidence. Retest failures after changes.
- [ ] Write `docs/compatibility.md` with verified setup, invocation, limitations and pending checks.
- [ ] **Acceptance** — For each supported host, run the full suite, pass all privacy, instruction-handling, stop and direct-answer cases, and pass at least 90% overall. Report counts and limitations. Keep unverified hosts labelled as targets.

### Phase 6B — Behavioural refinement and regression testing

- [x] Refine first-error guidance, evidence claims, session depth and closure, scripted evidence handling and report formats.
- [x] Preserve prior results and record the owner-reported session separately. Add eight synthetic regressions for 44 total.
- [x] Verify desktop access to all three resources and reproduce the E02 child process failure. Record [CLI observations](evals/evaluation-results.md) for E02, K03 and N01.
- [ ] Verify conditional loading in fresh teaching sessions with functioning process provisioning.
- [ ] Run remaining regressions including conflicting evidence, repeated difficulty, retrospective scripting, report lengths and natural closure. Keep Phase 6 acceptance open.

- [x] Owner approved Phase 6B implementation.

### Phase 6C — Final targeted verification

- [x] Record four bounded [runtime sessions](evals/evaluation-results.md) and distinguish variants, fallback and blocked loading.
- [x] Check package layout, links, privacy exclusions, teaching consistency and structural validation. Clarify missing-rubric behaviour.
- [ ] Retest the fallback change and verify conditional reads and formal reports on a provisioned host.

The v0.1.0 beta may proceed with documented limitations, incomplete coverage
and unverified secondary hosts. Full Phase 6 acceptance remains separate.

- [x] Owner approved Phase 6C verification.

## Phase 7 — Release preparation

### Phase 7A — Presentation and documentation review

- [x] Prepare a text-first README, [installation guide](docs/installation.md), [architecture notes](docs/architecture.md) and two illustrative exchanges.
- [x] Add contribution templates, [changelog](CHANGELOG.md) and [draft beta notes](docs/releases/v0.1.0-beta.md) for v0.1.0-beta.
- [x] Check documented copy commands in PowerShell and Git Bash on Windows, including refusal to overwrite existing files. Native macOS and Linux checks remain pending.
- [ ] Complete final documentation review.
- [ ] Confirm Git author and committer email visibility is acceptable before public distribution.

### Phase 7B — Visual branding

- [x] Integrate the approved [PNG banner](docs/assets/feynman-ai-banner.png) at full width with alt text, matching badges and a terminal prompt. Remove duplicated hero text.
- [x] Verify the original SHA-256 digest and 1774 × 887 dimensions. Keep the technical sections unchanged.

### Remaining release work

- [ ] Document architecture and privacy in `docs/architecture.md` and `docs/privacy.md`. Explain host retention limits and safe export practices.
- [ ] Update the README with tested installation and usage, a reviewed demo, compatibility, evaluation evidence and limitations.
- [ ] Check the MIT notice, contributor guidance, links, sensitive data exclusions and clean package contents. Repeat structural checks and behavioural regressions.
- [ ] Prepare release notes and a showcase using verified claims and synthetic examples.
- [ ] **Acceptance** — All P0 and planned first-release features have evidence or an explicitly approved scope change. Confirm documented setup in a clean workspace. Obtain separate authorization before publishing or pushing.
