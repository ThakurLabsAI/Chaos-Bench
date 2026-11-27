# CNR-Bench - research artifacts

**Release:** 0.2.0-alpha (27 November 2026)  
**Construct:** specification-conditioned mathematical execution

CNR-Bench studies whether language models execute explicit operational mathematical rules, honor item-local overrides, and preserve selected output relations under controlled transformations. The CNR label is a framing manipulation; it does not validate any proposed chaotic-number theory.

## Current study status

### CVS-2: completed diagnostic pilot

- 80 base-task clusters, four task families, 400 prompts per model.
- Evaluated Claude Opus 5.5, Claude Sonnet 5.5, and Qwen3-8B (4-bit NF4 direct).
- Raw audit independently recomputed 400/400 targets and reproduced 1,200/1,200 correctness and parseability values.
- CVS-2 prompts have already been evaluated and are now included as a public artifact. They are **not** a secret or contamination-resistant test split.
- The CVS-2 rate-classification override is imbalanced; Qwen's apparent 30%-to-70% improvement resulted from label prevalence and must not be interpreted as override competence.

### CVS-3: balanced confirmation design and human-review update

CVS-3 contains 120 base-task clusters and 600 prompts, with classification labels balanced 10/10/10 in each condition. Its deterministic build and gold checks passed. The authors report two independent reviews covering all 120 groups and 600 answers per reviewer, with 100% answer agreement, all cases marked valid, no issues, and confidence 5/5 throughout.

**Provenance qualification:** the completed reviewer workbooks were not present among the files inspected for this release update; the accessible workbook copies were blank templates. The reviewer outcomes are therefore author-reported rather than independently recalculated here. Reviewer-to-gold concordance and formal adjudication remain pending. CVS-3 model inference has not been run, and CVS-3 prompt items are deliberately not included in this public package.

## Repository layout

- `data/prompts_PUBLIC.jsonl`: CVS-2 public prompts (400 rows).
- `src/`: frozen CVS-2 scorer and response combiner.
- `notebooks/`: CVS-2 Claude API and Qwen Colab runners.
- `results/`: aggregate-only CVS-2 metrics.
- `paper/`: revised manuscript in Markdown, Word, and PDF formats.
- `docs/`: protocol, validation, release notes, dataset card, and CVS-3 review-status summary.
- `huggingface_dataset/`: files prepared for the CVS-2 Hugging Face dataset repository.

## Reproduction

See `docs/QUICKSTART.md`. Scoring requires an authorized private copy of the CVS-2 gold key, loaded locally only. Never pass gold targets to a model or upload private result archives.

## Release and contamination policy

CVS-2 prompts are exposed and have been evaluated. Do not advertise them as hidden test data. CVS-3 remains unexposed in this release and should stay private until the planned model inference is complete, unless the authors explicitly choose to release it as public/exposed data.

## Licensing

The code is MIT-licensed. The dataset license remains pending an explicit author decision; see `LICENSE-DATA.md`. The code license does not automatically license the dataset.

## Citation

See `CITATION.cff` and `paper/`.
