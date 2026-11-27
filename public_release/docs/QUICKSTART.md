# CVS-2 quick start and reproduction notes

CVS-2 has already been evaluated. The public prompt file is released as a research artifact and must not be described as a hidden or contamination-resistant holdout. The reported Claude and Qwen runs are complete; do not rerun them and overwrite their archived results.

## Re-score an authorized run

The scorer requires the private `gold_PRIVATE.jsonl` file, which is not included in the public repository. Maintainers should obtain it from the private maintainer bundle, keep it local, and never send it to model APIs. Example:

```bash
python src/score_study.py --prompts data/prompts_PUBLIC.jsonl --gold /secure/path/gold_PRIVATE.jsonl --responses responses_raw_PRIVATE.csv --out scored_PRIVATE
```

To combine Claude and Qwen responses:

```bash
python src/combine_and_score.py --prompts data/prompts_PUBLIC.jsonl --gold /secure/path/gold_PRIVATE.jsonl --responses claude_responses_raw_PRIVATE.csv qwen_responses_raw_PRIVATE.csv --out combined_scoring_PRIVATE
```

## Run a new model evaluation

The Colab notebooks under `notebooks/` request the private maintainer archive at runtime. Use a copy of the original CVS-2 private package and a new, clearly identified run directory. Do not overwrite the archived CVS-2 results. Store API credentials only in Colab Secrets. The Qwen arm requires a GPU.

## Publication and privacy

The public repository contains prompts, code, notebooks, and aggregate metrics only. Do not upload `gold_PRIVATE.jsonl`, `HUMAN_REVIEW_MAP_PRIVATE.csv`, raw outputs, checkpoints, item-level score files, pair diagnostics, or private ZIP files. The public prompt set is already evaluated. Genuine human mathematical review was not completed and is still required before confirmatory claims.

## Interpretation safeguards

Do not use Qwen classification override accuracy as evidence of threshold sensitivity: Qwen predicted `other_rate_pattern` for every classification item and its gold prevalence differs by condition. Opus/Sonnet hosted API and quantized Qwen inference were not compute-matched. The Sonnet 2,048-token sensitivity notebook and CVS-3 inference are planned follow-ups, not results.
