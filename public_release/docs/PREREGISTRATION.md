# CNR-Bench CVS-2 preregistration

**Study:** CVS-2 — Factorial Rule-Switch and Metamorphic Replication  
**Version:** 1.0  
**Generator seed:** 73190421  
**Items:** 400 prompts per model; 80 independent base-task clusters; four families; five prompts per base task  
**Benchmark scope:** CNR-Bench v0.3.1 operational specification, plus neutral mathematical framings

## 1. Research question

Does CNR-Bench distinguish a model's ability to execute a supplied operational mathematical specification from its tendency to reuse a default rule, and can this behaviour be measured independently of CNR terminology and ordinary numerical calculation?

The target construct is **specification-conditioned mathematical execution**. This study does not test whether the underlying chaotic-number theory is true, nor whether the source papers' claims about quantum computing, the Riemann Hypothesis, or Millennium problems are valid.

## 2. Why CVS-2 follows CVS-1

CVS-1 provided a useful pilot but left three key estimands unresolved in aggregate reporting: (i) default-answer intrusion on overridden items, (ii) paired metamorphic consistency versus correctness, and (iii) CNR-versus-neutral wording effects on the same mathematical instances. CVS-2 encodes those comparisons directly in a within-base-task factorial design. Every override item is constructed so its correct output differs from its paired default output.

## 3. Frozen design

There are 80 base-task clusters (20 per family). Each base task is represented by four prompts in a 2 × 2 design:

| Framing | Default rule | Explicit local override |
|---|---|---|
| CNR operational wording | 80 | 80 |
| Neutral mathematics wording | 80 | 80 |

A fifth prompt is a transformed companion for each base task, adding 80 metamorphic items. Total: **400 prompts per model**.

Families:

1. `step_speed`: multi-segment mean speed; override rescales all elapsed intervals.
2. `path_metrics`: multi-segment complex path length; override replaces Euclidean modulus with the explicitly stated L1 metric.
3. `regime_classification`: multi-step rate classification; override changes the low/high thresholds.
4. `mixing_rule`: two-stage complex-valued mixing; override changes the first-stage coefficient only.

All 80 default-versus-override gold pairs differ by construction. All 80 metamorphic transformed targets equal their linked base-task target. The transformed forms are: quarter-turn plus translation for Euclidean sequence/path quantities; joint value-and-time scaling for rate classification; and swap-plus-complement for the mixing identity.

The four factorial variants use the same operands and requested quantity within a base task. Each task is submitted in an independent stateless request. Request order is randomized separately per model. Models receive neither item IDs, pairing metadata, gold targets, nor reference answers.

## 4. Models and execution

Primary API arm: Claude Opus 5.5 (`claude-opus-5-5`) and Claude Sonnet 5.5 (`claude-sonnet-5-5`). Optional independent-family replication: Qwen3-8B in 4-bit NF4 on a free Colab T4. All models receive the exact same 400 user prompts. Cross-model differences are descriptive because provider, architecture, precision, and internal compute are not matched. For Claude, use the same API effort setting as CVS-1 (`medium`) but do not interpret equal effort labels as equal reasoning-token budgets.

The system prompt is intentionally minimal and does not instruct models to privilege overrides or identify metamorphic relations. The task prompt itself contains all operative definitions and local rules.

## 5. Preregistered outcomes

### Primary outcome A — local-rule intrusion

For each of the 80 overridden instances in each framing, calculate the **default-intrusion rate**: the proportion of override responses equal to the paired default-rule gold target, where the override target is known to differ. Report override accuracy and default intrusion separately. Also report the **correct switch-pair rate**: both the paired default and override responses are correct for the same base task.

### Primary outcome B — surface-form effect

Within each base task, compare CNR-framed and neutral-framed accuracy under the default rule and, separately, under the override rule. Report paired percentage-point differences and family-stratified cluster-bootstrap 95% confidence intervals. A ±10 percentage-point equivalence margin is preregistered. Claim practical equivalence only if the full confidence interval lies inside [−10, +10] percentage points; a non-significant difference alone is not evidence of equivalence.

### Primary outcome C — metamorphic correctness and consistency

Report (i) transformed-item accuracy, (ii) pair consistency (the model gives the same requested value/class on the transformed task and its linked base task), and (iii) **both-correct pair rate** (both answers are correct). Consistency alone is not success if both outputs are wrong.

### Secondary outcomes

- Accuracy, coverage, and parseability by condition and family.
- Default-to-override prediction change rate.
- Paired model comparisons on identical item IDs, with cluster-bootstrap intervals. Item-level McNemar exact p-values may be reported descriptively but do not account for dependence within a base-task cluster.
- Token usage, latency, API-returned model identifiers, run configuration, and estimated token costs.

No single blended score will be reported. No category-level model ranking will be claimed from 20 clusters per family.

## 6. Statistical analysis

The independent resampling unit is the **base-task cluster**, not the individual prompt. Use a family-stratified nonparametric bootstrap with 5,000 resamples, sampling 20 base clusters with replacement within each family. Report point estimates and percentile 95% intervals. Keep all five prompts in a sampled cluster together. The scoring script implements this rule.

The study is diagnostic, not a formal power guarantee. The four families are deliberately balanced, but the 80 generated clusters are synthetic and share task templates. Bootstrap intervals quantify variability over these generator-defined clusters; they do not substitute for external, independently authored test items.

## 7. Data integrity and human review

- Public prompts contain no target fields. Private targets are stored in `private/gold_PRIVATE.jsonl` and must never be sent to any model API.
- The CPU verifier recomputes all 400 targets from public prompt metadata without importing the generator and checks all default/override and metamorphic pair links.
- Two reviewers with appropriate mathematical competence should independently assess all 400 prompt instances while blinded to gold targets and model responses. Use the supplied review template. Resolve all `revise`/`invalid` items before confirmatory inference; edits require a new study version and new item IDs.
- Report raw reviewer agreement and Cohen's kappa (or a prevalence-robust alternative), adjudications, and excluded items. The automated verifier is not a human clarity review.

## 8. Decision rules

Evidence supporting the proposed construct would require all of the following pattern, not a single high accuracy score:

1. The model(s) can solve a meaningful share of default tasks in both frames.
2. On override targets that differ by construction, default-answer intrusion is measurably above zero for at least one evaluated model, or there is clear evidence of successful override adherence across models. The precise direction is itself informative; a near-zero intrusion rate supports reliable override compliance on this item distribution.
3. CNR-versus-neutral effects are small enough to satisfy the preregistered equivalence interval, or any difference is transparently explained as a framing sensitivity rather than attributed to math ability.
4. Metamorphic pair consistency and both-correct pair rate are reported separately.
5. Findings replicate directionally across at least two model families, with the inference-condition caveat retained.

If all models score near ceiling on every metric, the study is not discriminative enough. If performance is poor on default tasks, failures cannot be attributed specifically to specification-following. If all models show low override intrusion and high metamorphic pair success, the result supports reliable execution under this narrow set of explicit rules but does not validate broad mathematical reasoning or the original chaotic-number theory.

## 9. Limitations

This is a synthetic, controlled diagnostic. It samples four operational mathematical families and selected transformations only. CNR wording is a surface framing, not an independent scientific construct. Generated numeric tasks can still be solved by calculation. Results are not evidence about dynamical-systems chaos, quantum computation, or the source manuscripts' Millennium-problem claims. Independent human review, external item authoring, contamination review, and broader related-work comparison remain necessary before publication.
