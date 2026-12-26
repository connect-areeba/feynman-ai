<img src="docs/assets/feynman-ai-banner.png" width="100%" alt="Feynman AI — Learn by teaching. A waving pixel-art computer in green on black.">

[![Stage: beta candidate](https://img.shields.io/badge/stage-beta_candidate-65F521?style=flat-square&labelColor=080E08)](docs/releases/v0.1.0-beta.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-65F521?style=flat-square&labelColor=080E08)](LICENSE)
![Practice in English and Roman Urdu](https://img.shields.io/badge/practice-English_%2B_Roman_Urdu-65F521?style=flat-square&labelColor=080E08)

`>` **Can you explain what you think you know?**

Feynman AI is an Agent Skill that checks the reasoning behind your answers.
Explain a concept in your own words, get one focused question at a time and
try the idea in a new situation. It works inside a compatible AI assistant.

[Install](docs/installation.md) · [Explore an example](examples/cpp-pointers.md) · [Review the evidence](evals/evaluation-results.md) · [Beta notes](docs/releases/v0.1.0-beta.md)

> **Illustrative conversation · C++**
>
> **Learner** — With two `int` operands, `5 / 2` gives `2` because C++ rounds to the nearest even number.
>
> **Tutor** — You got `2` right. The rounding rule needs another look. What would that rule predict for `7 / 2`?
>
> **Learner** — It would give `4`, but my program prints `3`.
>
> **Tutor** — That difference is the clue. Integer division discards the fractional part, so `3.5` becomes `3`. Your first example happened to fit both rules.

## Why Feynman AI exists

A correct prediction can hide a faulty rule. Teaching the idea back makes the
rule visible. A small change to the example gives you a way to test it.

## Key features

- Practise in English, Roman Urdu or a mix while keeping code intact.
- Start with a short explanation or bring your own attempt.
- Get progressively stronger hints, ask for a direct answer or stop immediately.
- Track which corrections you explained yourself and where you needed help.

## Installation

With a local copy of the repository, open its root in Codex. The
[skill folder](.agents/skills/feynman-ai/SKILL.md) is already in place.
In Codex CLI or the IDE extension, type `$` to select the skill.
See [OpenAI's skills guide](https://developers.openai.com/codex/skills/).

For an existing project or personal installation, follow the
[PowerShell and macOS/Linux instructions](docs/installation.md).
They include update and removal steps. The skill adds no runtime dependencies.

## Quick start

**English**

```text
$feynman-ai Quick check. I think every recursive function stops
as long as it has a base case. Test my reasoning.
```

**Roman Urdu**

```text
$feynman-ai Binary search ki meri samajh check karo.
Roman Urdu mein aik waqt mein aik sawal poochna.
```

<details>
<summary>Illustrative Roman Urdu conversation</summary>

**Learner** — Mujhe lagta hai binary search har list mein kaam karti hai.

**Tutor** — List `[8, 2, 5, 1, 9]` mein beech ka number `5` hai. Agar `8` dhoondte waqt sirf daayi taraf dekho, toh kya hoga?

**Learner** — `8` toh baayi taraf hai. Woh miss ho jayega.

**Tutor** — Haan. Yahan list sorted nahi thi, is liye beech ka number dekh kar aadhi list chhorna sahi nahi tha.

[Read a longer Roman Urdu example](examples/binary-search-roman-urdu.md)

</details>

## Five-stage learning workflow

1. **Identify** one learning goal.
2. **Explain** the idea in your own words.
3. **Find the gap** by checking a prediction or its cause.
4. **Refine** the explanation with as much help as needed.
5. **Teach again** and apply the idea to a fresh case.

The tutor can skip steps you have already shown.

## Teaching modes

| Choose | For |
| --- | --- |
| Quick check | One claim or prediction |
| Standard practice (default) | One mechanism and a fresh application |
| Deep dive | A wider question with a boundary case or variation |

[Challenge mode](examples/challenge-mode.md) is opt-in. The tutor labels a
deliberate mistake before presenting it. Stopping ends the exercise immediately.

## Assessment methodology

The [evidence rubric](.agents/skills/feynman-ai/references/assessment-rubric.md)
looks at accuracy, causal reasoning, clarity, independent application,
recognition of limits and misconception correction. Each judgment needs
evidence. Confidence is optional. There is no combined mastery score.

## Session reports and checkpoints

Ask for a quick summary, a standard assessment or a detailed report.
A [portable checkpoint](examples/checkpoint-resumption.md) carries the goal,
evidence, assistance and open gaps into another chat. Copied or scripted
answers leave independent understanding uncertain.

<details>
<summary>Example request to finish a session</summary>

```text
End here. Give me a short assessment and a checkpoint in chat.
Separate what I explained independently from what needed hints.
```

</details>

## Architecture

One Markdown entry file links to two references and a report template.
The host supplies the model and conversation context.
[Explore the architecture](docs/architecture.md).

## Evaluation methodology and results

The [suite](evals/scenarios.md) contains **44 authored scenarios**. Across
revisions, seven original cases and four additional variants ran in Codex.
The other 33 have no runtime attempt. These counts describe coverage only.

[Recorded results](evals/evaluation-results.md) separate runtime evidence,
owner-reported observations and structural checks. The [examples](examples/recursion.md)
are fictional. Learning outcomes have not been measured.

## Compatibility

| Host | Evidence |
| --- | --- |
| Codex CLI | Selected runtime sessions. Resource reads blocked in the tested environment. |
| Codex desktop | Owner-reported practice and direct maintainer reads of all three resources. |
| Google Antigravity App | [Documented installation path](https://antigravity.google/docs/skills/). Project compatibility unverified. |

## Privacy

The skill keeps learning details in the conversation by default and requires
permission for a specific export. Your host controls retention and logging.
Use invented examples in public reports.

## Known limitations

Responses depend on the host model and available context. Automatic resource
loading remains unverified. CLI process provisioning blocked the rubric read.
The latest fallback change directs the tutor to give qualitative feedback
when the rubric is missing. Its runtime retest is pending.

## Contributing

[Share a reproducible example](CONTRIBUTING.md), review a Roman Urdu exchange
or check an explanation for technical accuracy.

## License

[MIT](LICENSE) © 2026 connect-areeba.

## Acknowledgements

Inspired by the Feynman technique of learning through explanation.
Packaged using the [Agent Skills specification](https://agentskills.io/specification).
