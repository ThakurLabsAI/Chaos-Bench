# CNR-Bench research handoff - revision 2

**Updated:** 27 November 2026  
**Project status:** completed CVS-2 pilot and raw audit; CVS-3 balanced design with positive author-reported two-reviewer summary; CVS-3 gold-concordance/source-workbook verification and model inference still pending.

## 1. Research construct

The defensible construct is **specification-conditioned mathematical execution**: whether a model executes explicitly stated operational mathematical definitions, follows an item-local rule replacement when it changes the requested operation, and preserves selected mathematical relations under transformations. CNR terminology is a framing manipulation, not a claim that the proposed chaotic-number theory is true or that the benchmark tests dynamical-systems chaos.

## 2. Experiment history

### CVS-1 - initial pilot

An exploratory precursor. Its results are not merged into CVS-2 and should not be presented as part of the CVS-2 score tables.

### CVS-2 - matched pilot (completed)

- 80 base-task clusters, 20 per family; 400 prompts per model.
- Five prompts per cluster: default CNR, default neutral, override CNR, override neutral, metamorphic.
- Evaluated Claude Opus 5.5, Claude Sonnet 5.5, and Qwen3-8B 4-bit NF4 direct inference.
- 800 Claude and 400 Qwen successful responses.
- Condition accuracies: Opus 98.75, 98.75, 97.50, 91.25, 83.75%; Sonnet 18.75, 21.25, 25.00, 22.50, 20.00%; Qwen 7.50, 7.50, 7.50, 18.75, 17.50% (condition order: default CNR, default neutral, metamorphic, override CNR, override neutral).
- Cross-model comparisons are descriptive, not compute-matched.

### CVS-2 raw-response audit (completed)

- Prompt/gold/system hashes matched.
- All 400 gold targets recomputed independently.
- All 80 default/override target pairs differed; all 80 metamorphic targets matched their linked default targets.
- Independent JSON-aware parsing/rescoring matched the maintained scorer on 1,200/1,200 correctness and 1,200/1,200 parseability decisions.
- Qwen emitted `other_rate_pattern` on all 100 classification prompts. The 30% versus 70% accuracy difference was entirely explained by the gold prevalence shift, not threshold-sensitive behaviour.
- Opus showed 76/80 linked-reference metamorphic consistency and 76/80 both-correct linked pairs; report the distinct CNR-reference/neutral-reference metrics separately.
- Sonnet had 22 `max_tokens` terminations at the 512-token cap.

### Sonnet token-cap sensitivity (prepared, not run)

A same-item higher-output-cap notebook was prepared. No sensitivity results exist. Keep the original 512-token experiment and any future rerun as separate protocol conditions.

### CVS-3 - balanced confirmation design (built; reviewer summary supplied; inference not run)

- 120 base-task clusters, 30 in each of four families; 600 prompts per model.
- Five conditions per cluster.
- Classification targets balanced 10/10/10 among `uniform_low`, `uniform_high`, `other_rate_pattern` in every condition.
- All 120 default/override target pairs differ; all 120 metamorphic target links were verified.
- Deterministic independent CPU verifier and scorer smoke tests passed.
- The author-supplied human-review summary reports two reviewers completed 120/120 groups and 600/600 answers each; both marked all groups valid, recorded no issues, assigned confidence 5/5 throughout, and had 600/600 exact answer agreement. Working was reportedly non-trivial and approximately 350 characters on average.
- **Evidence caveat:** completed reviewer worksheets were not included among the files accessible during this revision. The two accessible CVS-3 workbook copies were blank templates (0 filled answers/decisions). The review summary is therefore author-reported, not independently recalculated. Reviewer-to-gold concordance is not established by inter-reviewer agreement alone.
- **Adjudication status:** provisional no-change recommendation; formal adjudication requires the actual filled workbooks, SHA-256 archive, private slot-map/gold analysis, reviewer qualification note, and signed record.
- **Model status:** no CVS-3 inference results. Keep all CVS-3 prompts/private gold outside the public package until inference completes or the authors explicitly choose to expose the test set.

## 3. Release boundary

### Public GitHub/Hugging Face release

May include:
- CVS-2 public prompts and frozen scorer;
- CVS-2 aggregate metric CSVs and manuscript;
- CVS-2 inference notebooks and reproduction instructions;
- CVS-3 design/protocol description and de-identified author-reported review-status note with explicit provenance caveat;
- no CVS-3 prompt items in this release.

Must not include:
- any `gold_PRIVATE` file or answer-key derivation;
- reviewer slot maps, private keys, raw model responses, API logs, item-level scores, pair diagnostics, or private result archives;
- reviewer names, contact details, or raw review sheets.

CVS-2 public prompts have already been evaluated and should not be called an unexposed or contamination-resistant hidden test set. CVS-3 prompts remain withheld pending model inference.

### Licensing

The code is MIT-licensed. The dataset license is still an author decision; no license should be inferred from the code license. Keep the Hugging Face dataset card at `license: other` with the explanation that terms are pending until the authors choose and document a data license.

## 4. Immediate research priorities

1. Recover the completed CVS-3 reviewer workbooks and store private SHA-256 hashes.
2. Run the CVS-3 human-review analyzer against the frozen slot map and private gold; calculate answer-key concordance and issue queue.
3. Complete and sign the formal adjudication record; revise version and hashes if any prompt/gold change is required.
4. Add a non-identifying reviewer training/experience statement and independent-review attestation.
5. Run CVS-3 inference under the preregistered model/token protocol. Preserve raw outputs, run metadata, prompt hashes, stop reasons, and token usage.
6. Audit scoring, report balanced classification metrics (accuracy, balanced accuracy, macro-F1, confusion counts, per-class precision/recall, constant-label baselines), override intrusion/switching/correct-switch rates, and metamorphic consistency versus both-correct pairs.
7. Run the Sonnet output-budget sensitivity study separately.
8. Obtain an independently authored external set; do not call the authoring template external validation.
9. Finalize data licensing before public release of dataset files.

## 5. Reproduction pointers

CVS-2 scoring (private gold required locally):

```bash
python src/score_study.py \
  --prompts data/prompts_PUBLIC.jsonl \
  --gold private/gold_PRIVATE.jsonl \
  --responses responses_raw_PRIVATE.csv \
  --out scored_PRIVATE
```

CVS-2 raw audit:

```bash
python cvs2_private_results_audit.py \
  --maintainer-zip CNR_Bench_CVS2_PRIVATE_MAINTAINER.zip \
  --result-zip CNR_Bench_CVS2_CLAUDE_RESULTS_PRIVATE.zip \
  --result-zip CNR_Bench_CVS2_QWEN_REPLICATION_PRIVATE.zip \
  --out cvs2_audit_PRIVATE
```

Do not run CVS-3 inference until the private human review analyzer and adjudication gates above have been completed.
