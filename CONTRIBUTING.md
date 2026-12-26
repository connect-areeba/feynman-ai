# Contributing to Feynman AI

Start with the [project overview](README.md) and [roadmap](PLAN.md). Phase 2 establishes the repository. Reviews of the learning design, terminology and evaluation cases are welcome. The teaching skill is still planned.

## Report a bug

Describe the smallest reproducible case. Include the host, version and language where relevant, a synthetic input, the expected response and the actual behaviour. Explain why the difference matters. For documentation issues, include the file and section.

Replace real conversations with invented examples. Remove names, school details, access tokens and local paths. Keep private exports out of patches and issue reports.

## Propose a feature

Describe the learning problem, one realistic interaction and a way to tell whether the change helps. Explain how it fits the five stages and whether it adds dependencies or stores learner data. Discuss large changes before building them.

## Review educational accuracy

- Check definitions, code predictions and corrections against a reliable source. Link the source when a claim is disputed or specialized.
- Explain where an analogy stops working. Flag examples that reward memorized phrases without checking reasoning.
- Label deliberate mistakes in challenge exercises and include a correct resolution in the same example.

## Contribute in English or Roman Urdu

Include a natural learner prompt and the intended meaning. Preserve code and familiar technical terms. Accept spelling variants that preserve meaning. Include at least one mixed-language turn when changing bilingual guidance.

For example, a learner might say “Pointer mein actual value hoti hai, right?” A useful test checks whether the tutor notices the address/value confusion while staying in the learner’s preferred language. Ask a fluent reviewer to check nuance when uncertain.

## Submit a focused change

1. Work on a short-lived branch from `main`. Read [AGENTS.md](AGENTS.md) for package conventions.
2. Update the affected documentation and roadmap items. Check links and run `git diff --check`.
3. For behaviour changes, supply a scenario with expected outcomes and failure conditions. Once the skill exists, run it in a fresh conversation, then test a nearby case that should behave differently.
4. Record actual observations separately from examples. Report the agent, available version details and any tests you could not run. Compare meaning and behaviour rather than exact phrasing.
5. Review `git diff --cached` for private data. Use a focused commit such as `docs: clarify the hint sequence`. Summarize the change, evidence and limitations in your pull request.

Contributions are intended for distribution under the [MIT license](LICENSE).
