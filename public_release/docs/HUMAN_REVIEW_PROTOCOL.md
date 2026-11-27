# CVS-2 blind human review protocol

1. Give each reviewer a separate copy of `review/HUMAN_REVIEW_TEMPLATE.csv`. It contains 400 prompts under opaque, shuffled review IDs. It omits benchmark item IDs, family labels, condition labels, gold targets, rationales, model responses, model names, and scores. The reverse map from review IDs to benchmark IDs is private and must not be shared with reviewers.
2. Two reviewers work independently and must not discuss items before locking their annotations. For every prompt, set only your assigned reviewer status column to `valid`, `revise`, or `invalid` and explain the decision. Review mathematical well-posedness, completeness of definitions, local-rule precedence, notation, unit clarity, requested output precision, and whether the answer is uniquely gradeable.
3. Reviewers should not inspect the private gold key or model outputs while annotating.
4. After both reviews are complete, an adjudicator consults the private targets and independently recomputes any disputed answer. Record every adjudication. Do not silently edit the prompt or key.
5. After annotations are locked, restore benchmark IDs using the private reverse map and compute raw agreement and Cohen's kappa (or a prevalence-robust alternative). Any prompt or target change requires a new item ID and a new study version. Do not replace CVS-2 items after seeing model outputs.
6. Report overall and family-level raw agreement, Cohen's kappa (or a suitable alternative if prevalence makes it misleading), counts of valid/revise/invalid items, reasons for exclusions, and all changes made before inference.

Reviewer competence should include complex-number arithmetic, elementary numerical methods, or formal specification reading. A reviewer should be able to independently solve the task without relying on the supplied gold answer.

## Agreement analysis

After both reviewers have locked all rows, run the private summary script:

```bash
python src/analyze_human_review.py --reviews review/HUMAN_REVIEW_TEMPLATE.csv --map private/HUMAN_REVIEW_MAP_PRIVATE.csv --out human_review_summary_PRIVATE.json
```

The script reports overall, family-level, and condition-level raw agreement and Cohen's kappa. Keep the summary private until prompt-level annotations have been checked for identifying notes; publish only appropriately aggregated statistics.
