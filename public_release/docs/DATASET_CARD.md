# CVS-2 dataset card

## Summary

CVS-2 is a synthetic diagnostic suite for evaluating whether a language model executes explicitly supplied operational mathematical rules, follows item-local counterfactual overrides, is insensitive to a change in CNR versus neutral framing, and produces consistent outputs on selected mathematically invariant transformations.

## Composition

- 80 base-task clusters, 20 each in four families.
- 400 prompts per model.
- Five prompts per base task: CNR/default, neutral/default, CNR/override, neutral/override, and one metamorphic companion.
- Short-answer targets: real numbers to three decimals, complex real/imaginary pairs to three decimals, or one of three rate-classification labels.

## Intended use

Controlled model evaluation and method development for specification-conditioned mathematical execution. It is not a general mathematical-ability leaderboard, nor a test of the truth of any proposed chaotic-number theory.

## Excluded claims

CVS-2 does not evaluate dynamical-systems chaos, quantum-computing validity, the Riemann Hypothesis, Navier–Stokes, or other Millennium Prize problems. The task conventions are explicit operational definitions selected for this benchmark.

## Data generation and validation

Items are generated from a fixed pseudorandom seed. An independent verifier recomputes every target from the public prompt metadata. All override targets are checked to differ from their paired default targets, and all metamorphic targets are checked against their linked default targets. This is not a substitute for blind human prompt review.

## Known limitations

The suite is synthetic, contains four related mathematical task families, and has 20 base clusters per family. It is designed for matched, within-instance comparisons; its results should not be interpreted as broad external validity. Template dependence may remain. The human-review template must be completed and reported before confirmatory publication.

## Privacy and splits

The prompts are in `data/prompts_PUBLIC.jsonl`. The answer key and rationales are in the private maintainer package only. Never send the private key to models or publish it alongside a still-held-out test set.


## CVS-3 follow-on status (27 November 2026)

The public dataset remains CVS-2 only. CVS-3 is a balanced 120-cluster/600-prompt design with author-reported dual-review results, but the completed reviewer workbooks were not available for independent verification in this release workspace. Gold concordance and formal adjudication remain pending; CVS-3 inference is unrun. CVS-3 prompt items are withheld.
