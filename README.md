# Feynman AI

**Learn by teaching.**

Feynman AI is an open-source Agent Skill for learners who want to explain a concept, find gaps in their reasoning and try what they know on a fresh problem.

**Status — Phase 6C, v0.1.0 beta candidate.** The [skill](.agents/skills/feynman-ai/SKILL.md) has limited Codex runtime evidence. Google Antigravity remains unverified.

In the tested Codex CLI environment, process provisioning blocked resource reads.
All three files were readable directly in Codex desktop. Automatic loading
remains unverified. Without the rubric, expect qualitative feedback only.

## Why teach it back?

A student might recite “a pointer stores an address” and still expect changing the pointer to change the original variable. A prediction about a few lines of unfamiliar code can reveal that gap.

The goal is to turn an existing AI assistant into a learning partner that listens to the learner’s explanation, focuses on one misconception at a time and asks for evidence that the idea now makes sense.

## The five-stage method

1. **Identify.** Agree on a topic, prior knowledge, learning objective and depth.
2. **Explain.** Invite the learner to teach a beginner in their own words.
3. **Identify gaps.** Look for missing reasoning, unexplained terms and contradictions.
4. **Revisit and refine.** Use a targeted question, a hint or a focused example to address the most important gap.
5. **Simplify and teach again.** Rebuild the explanation and apply it in a new situation.

```mermaid
flowchart TD
    A[1. Identify the goal] --> B[2. Explain in your own words]
    B --> C[3. Identify gaps]
    C -->|Gap found| D[4. Revisit and refine]
    D --> B
    C -->|Ready to apply| E[5. Simplify and teach again]
    E --> F{Can the learner apply the idea independently?}
    F -->|Needs support| D
    F -->|Yes| G[Summarize evidence and next steps]
```

The instructions let learners ask for a direct explanation or stop at any stage.

Choose a quick check for one claim, standard practice (the default) for one mechanism and a fresh application, or a deep dive for a wider goal. After an initial mistake, expect a targeted hint when useful. Further exercises are optional once the goal is met.

## Core instructions

- **English and Roman Urdu from the start.** Learners can mix languages while keeping technical terms and code intact.
- **Guided practice.** One question at a time, beginner introductions, progressive hints, simple analogies and adaptive difficulty for technical and everyday topics.
- **Misconception tracking.** Revisit conflicting evidence. Scripted or assisted answers can illustrate a result while leaving independent understanding uncertain.

## Optional learning tools

- **[Evidence rubric](.agents/skills/feynman-ai/references/assessment-rubric.md).** Review six dimensions separately using specific learner responses, without a combined score.
- **Confidence reflection.** Compare before and after self-assessments separately from evidence of understanding.
- **[Challenge mode](.agents/skills/feynman-ai/references/teaching-strategies.md).** Opt in to diagnose one clearly labelled error. Normal practice includes a correction and a fresh example. A stop ends the exercise immediately.
- **[Reports and checkpoints](.agents/skills/feynman-ai/assets/session-report.md).** Choose a quick summary, concise standard assessment (default) or detailed assessment. Portable checkpoints preserve evidence limits. Restored claims need fresh evidence. Saving data requires explicit permission.

## Explore the project

Start with [five personal Codex trials](evals/manual-testing.md) if you want to practise before reading the examples.

These nine dialogues are fictional teaching examples.

- Follow a misconception through [C++ pointers](examples/cpp-pointers.md), [recursion](examples/recursion.md) or [binary search in Roman Urdu](examples/binary-search-roman-urdu.md).
- Start from scratch with [photosynthesis](examples/photosynthesis.md) or apply a rule to [everyday queues](examples/everyday-concept.md).
- Explore [challenge mode](examples/challenge-mode.md), [confidence reflection](examples/confidence-reflection.md), a [partial report](examples/session-report.md) and [checkpoint resumption](examples/checkpoint-resumption.md).

The [evaluation guide](evals/README.md) covers [44 scenarios](evals/scenarios.md). [Recorded observations](evals/evaluation-results.md) cover seven original cases and four additional variants across revisions. The latest fallback clarification has only been reviewed statically. The owner-reported manual session is separate from those counts.

## Development roadmap

| Phase | Milestone | Status |
| --- | --- | --- |
| 1 | Research and architecture | Approved |
| 2 | Repository foundation | Approved |
| 3 | Core teaching workflow | Approved |
| 4 | Teaching strategies, assessment and reports | Approved |
| 5 | Examples and behavioural evaluations | Approved |
| 6 | Cross-agent testing | Targeted verification complete, broader testing open |
| 7 | Release preparation | Planned |

See the [development plan](PLAN.md) for acceptance criteria and progress.

## Contributing

Reviews of educational accuracy, realistic test cases and Roman Urdu phrasing are welcome. Read the [contribution guide](CONTRIBUTING.md) before sharing examples. Use fictional learner data.

## License

Released under the [MIT license](LICENSE).
