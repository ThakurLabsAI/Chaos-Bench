---
language:
- en
task_categories:
- text-generation
size_categories:
- n<1K
license: other
pretty_name: CNR-Bench CVS-2
---

# CNR-Bench CVS-2

CNR-Bench CVS-2 is a synthetic diagnostic prompt set for studying **specification-conditioned mathematical execution** in language models. It contains 400 prompts arranged as 80 matched base-task clusters across four operational-mathematics families.

## Intended use

Controlled evaluation of explicit operational-rule execution, item-local overrides, matched CNR-versus-neutral framing, and selected metamorphic relations. The term CNR is a prompt-framing manipulation, not a validation of a new number system or dynamical-systems theory.

## Composition

Each base-task cluster contributes four prompts from a 2 x 2 design (CNR/neutral framing x default/override rule) plus one metamorphic companion. The families are step speed, path metrics, regime classification, and two-stage complex mixing. The public file is `data/prompts_PUBLIC.jsonl`.

## Results and caveats

The accompanying manuscript and aggregate CSVs report evaluations of Claude Opus 5.5, Claude Sonnet 5.5, and Qwen3-8B in a 4-bit NF4 direct-inference configuration. These configurations are not compute-matched; comparisons are descriptive. The raw audit identified a target-prevalence confound in CVS-2 rate classification: Qwen predicted `other_rate_pattern` for all classification prompts, while the target prevalence of that label changed from 6/20 in default conditions to 14/20 in override conditions.

CVS-2 is a diagnostic pilot, not a validated broad mathematics benchmark. It does not validate any proposed chaotic-number theory. The prompt set has already been evaluated and is now public; it must not be represented as a contamination-resistant hidden test.

## CVS-3 follow-on status (not included in this dataset)

A balanced CVS-3 design has 120 base-task clusters and 600 prompts, with 10 examples per classification label in each condition. The authors report dual independent review of 120/120 groups and 600/600 prompt answers per reviewer, perfect reviewer-to-reviewer answer agreement, unanimous `valid` decisions, no issue flags, and confidence 5/5 throughout. The completed reviewer workbooks were not available for independent verification in the release workspace; this is an author-reported summary. Reviewer-to-gold concordance and formal adjudication remain pending, and CVS-3 model inference has not been run. CVS-3 prompts are withheld from this dataset to preserve the planned evaluation.

## Data access and licensing

This repository contains CVS-2 public prompts and aggregate metrics only. Gold answers, raw model responses, item-level scores, and private reviewer mappings are not included. The dataset license remains subject to author confirmation; see `LICENSE-DATA.md`. Code is separately MIT-licensed.

## Files

- `data/prompts_PUBLIC.jsonl`: CVS-2 prompt set.
- `results/`: aggregate CVS-2 metrics.
- `paper/`: revised manuscript.
- `docs/`: preregistration, build validation, and review-status updates.
