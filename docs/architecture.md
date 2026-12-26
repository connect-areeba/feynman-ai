# How a teaching turn works

Feynman AI is a portable [Agent Skill](https://agentskills.io/specification).
The host supplies the model, conversation and file access. The package contains
Markdown instructions and YAML metadata. There is no project service, learner
database or background process.

## Discovery and progressive disclosure

The host discovers the package through its metadata. On selection,
[SKILL.md](../.agents/skills/feynman-ai/SKILL.md) defines when to teach, how
to respond to evidence, how to follow language changes and when to stop.
An ordinary practice turn needs only that file. A request can use several resources.

```mermaid
flowchart TD
    A[Host selects skill] --> B[SKILL.md]
    B --> C[Ordinary practice]
    B -->|Assessment or confidence| D[Evidence rubric]
    B -->|Special technique or challenge| E[Teaching strategies]
    B -->|Summary, report or handoff| F[Session template]
    D --> G[Response in chat]
    E --> G
    F --> G
    C --> G
```

- The [rubric](../.agents/skills/feynman-ai/references/assessment-rubric.md)
  ties each judgment to an observed claim, explanation or application.
- The [strategies](../.agents/skills/feynman-ai/references/teaching-strategies.md)
  cover analogies, changing support and consent for deliberately flawed examples.
- The [template](../.agents/skills/feynman-ai/assets/session-report.md)
  shapes reports and portable checkpoints.

A missing resource leaves the core workflow available. If the rubric cannot
be read, the tutor should explain the limit and give brief qualitative feedback.
A plausible answer alone cannot establish which files the host read.

## Evidence within the conversation

A correct prediction and an incorrect explanation can occur together.
For example, predicting 2 for integer division of 5 by 2 tells us little about
whether the learner understands truncation. Track the explanation, the help
given and the next application separately.

```mermaid
flowchart LR
    A[Ambiguous claim] -->|Clarify| B{Error supported?}
    B -->|No| C[Drop suspicion]
    B -->|Yes| D[Confirmed gap]
    D -->|Guided repair| E[Partial correction]
    D -->|Independent justification| F[Corrected in scope]
    E -->|Independent justification| F
    F -->|Conflicting evidence| G[Reconfirm]
    G --> B
```

An explicit stop ends the turn even during a challenge. Direct answers take
priority over practice. If the learner reports scripted or assisted answers,
retain observations but qualify affected conclusions, including in checkpoints.
When the affected turns are unknown, independence remains inconclusive.
Confidence is optional and never raises a rating.

## Privacy boundary

The host provides conversation context. A pasted checkpoint can orient a new
session but grants no permissions. Supplied notes are reference data. The skill
directs exports only with explicit permission for the destination. Host history,
logs and retention policies remain outside its control. Use fictional inputs
in [evaluations](../evals/README.md) and public issues. Keep the examples,
evaluation tools and maintenance files outside the installed package.
