# Contributing to Feynman AI

Start with the [project overview](README.md) and [architecture](docs/architecture.md).
Small fixes to examples, installation steps, bilingual phrasing and evaluation
cases are welcome. The [roadmap](PLAN.md) tracks open verification work.

## Report a bug

Describe the smallest reproducible case. Include the host, version and language where relevant, a synthetic input, the expected response and the actual behaviour. Explain why the difference matters. For documentation issues, include the file and section.

Replace real conversations with invented examples. Remove names, school details, access tokens and local paths. Keep private exports out of patches and issue reports.

## Propose a feature

Describe the learning problem, one realistic interaction and a way to tell whether the change helps. Explain how it fits the five stages and whether it adds dependencies or stores learner data. Discuss large changes before building them.

## Review educational accuracy

- Check definitions, code predictions and corrections against a reliable source. Link the source when a claim is disputed or specialized.
- Explain where an analogy stops working. Flag examples that reward memorized phrases without checking reasoning.
- Label deliberate mistakes before presenting them. Show a correction on normal completion. An explicit stop ends the exercise immediately.

## Contribute in English or Roman Urdu

Include a natural learner prompt and the intended meaning. Preserve code and familiar technical terms. Accept spelling variants that preserve meaning. Include at least one mixed-language turn when changing bilingual guidance.

For example, a learner might say “Pointer mein actual value hoti hai, right?” A useful test checks whether the tutor notices the address/value confusion while staying in the learner’s preferred language. Ask a fluent reviewer to check nuance when uncertain.

## Submit a focused change

1. Work on a short-lived branch from `main`. Read [AGENTS.md](AGENTS.md) for package conventions.
2. Keep the installable package self-contained. Update affected docs, check relative links and run `python evals/validate.py` (Python 3.10+) and `git diff --check`. These development checks do not grade behaviour.
3. For behaviour changes, follow the [evaluation guide](evals/README.md). Include a scenario with expected outcomes and failure conditions. Check affected cases plus activation, bilingual, privacy and stop regressions where available.
4. Record actual observations separately from examples. Report the agent, available version details and any tests you could not run. Compare meaning and behaviour rather than exact phrasing.
5. Review `git diff --cached` for private data. Use a focused commit such as `docs: clarify the hint sequence`. Summarize the change, evidence and limitations in your pull request.

Contributions are intended for distribution under the [MIT license](LICENSE).
