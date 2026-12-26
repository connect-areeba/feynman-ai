# Feynman AI

**Learn by teaching.**

Feynman AI is a planned open-source Agent Skill for learners who want to explain a concept, find gaps in their reasoning and try what they know on a fresh problem.

**Status — Phase 2, repository foundation.** The project has a development plan, contribution guidelines and an MIT license. There is no runnable skill yet. Codex and Google Antigravity are target hosts. Compatibility and learning outcomes remain untested.

## Why teach it back?

A student might recite “a pointer stores an address” and still expect changing the pointer to change the original variable. A prediction about a few lines of unfamiliar code can reveal that gap.

The goal is to turn an existing AI assistant into a learning partner that listens to the learner’s explanation, focuses on one misconception at a time and asks for evidence that the idea now makes sense.

## The proposed five-stage method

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

Learners will be able to ask for a direct explanation or stop at any stage.

## Planned features

- **English and Roman Urdu from the start.** Learners can mix languages while keeping technical terms and code intact.
- **Guided practice.** One question at a time, beginner introductions, progressive hints, simple analogies and adaptive difficulty for technical and everyday topics.
- **Misconception tracking.** Connect an initial belief to its correction and a later example that shows what changed.
- **Optional confidence checks.** Compare before and after self-assessments separately from evidence of understanding.
- **Challenge mode.** Ask learners to repair a clearly labelled flawed explanation, then explicitly resolve the error.
- **Private session summaries.** Offer revision suggestions, Markdown reports and optional checkpoints. Saving session data will require permission.

## Development roadmap

| Phase | Milestone | Status |
| --- | --- | --- |
| 1 | Research and architecture | Approved |
| 2 | Repository foundation | Prepared for review |
| 3 | Core teaching workflow | Planned |
| 4 | Teaching strategies, assessment and reports | Planned |
| 5 | Examples and behavioural evaluations | Planned |
| 6 | Cross-agent testing | Planned |
| 7 | Release preparation | Planned |

See the [development plan](PLAN.md) for acceptance criteria and progress.

## Contributing

Reviews of educational accuracy, realistic test cases and Roman Urdu phrasing are welcome. Read the [contribution guide](CONTRIBUTING.md) before sharing examples. Use fictional learner data.

## License

Released under the [MIT license](LICENSE).
