# CNR-Bench: Specification-Conditioned Mathematical Execution in Language Models

## A completed CVS-2 pilot and a human-review update for the balanced CVS-3 confirmation design

**Anonymous authors**  
Institutional affiliations and correspondence details omitted for review  
**Manuscript status:** CVS-2 pilot results reported; CVS-3 dual-review outcomes are author-reported and await source-workbook verification; CVS-3 model inference remains unrun  
**Version:** Research manuscript revision 2, 27 November 2026

### Abstract

Language-model evaluations often reduce performance to exact-answer accuracy, even when the intended behaviour depends on applying a task-specific mathematical convention rather than a familiar default. We introduce CNR-Bench as a diagnostic evaluation of *specification-conditioned mathematical execution*: the ability to interpret explicit operational definitions, apply an item-local rule replacement, and preserve a specified output under a mathematically invariant transformation. The completed CVS-2 pilot contains 80 base-task clusters across four families and 400 prompts per model. We evaluate Claude Opus 5.5, Claude Sonnet 5.5, and Qwen3-8B in a 4-bit NF4 direct-inference configuration. Condition accuracy ranges from 83.8% to 98.8% for Opus, 18.8% to 25.0% for Sonnet, and 7.5% to 18.8% for Qwen. An independent raw-response audit recomputes all 400 answer targets, verifies the 80 default/override and 80 metamorphic target relationships, and reproduces the maintained scorer's correctness and parseability decisions for all 1,200 responses. It identifies a classification-label prevalence confound in CVS-2 and 22 Sonnet output-cap terminations. We then describe CVS-3, a balanced confirmatory design with 120 base-task clusters and 600 prompts. A reviewer summary supplied by the authors reports two independent reviews covering all 120 clusters and 600 prompt answers per reviewer, with 100% answer agreement, all cases marked valid, no issues recorded, and confidence 5/5 throughout. However, the completed reviewer workbooks were not available among the files inspected for this revision; the only accessible workbook copies were blank templates. The review summary is therefore reported as author-supplied rather than independently reanalysed. CVS-3 model inference has not been run. We position CVS-2 as a diagnostic pilot and CVS-3 as a human-review-reported, not-yet-evaluated confirmatory design—not as a validated general measure of mathematical reasoning.

**Keywords:** language-model evaluation; specification following; mathematical execution; rule overrides; metamorphic testing; construct validity; human review; benchmark audit

---

## 1. Introduction

A model can return the right number for different reasons. It may have applied the stated definitions, relied on a familiar default procedure, exploited a regularity in the answer distribution, or produced a correct result by coincidence. Conversely, a model may recognize the active rule but make a numerical error. A score that reports only exact-answer accuracy does not distinguish these behaviours.

This distinction matters whenever a user supplies task-local conventions. A path-length calculation may replace the Euclidean norm with an explicitly defined alternative; a local instruction may rescale elapsed times; or a classification task may replace its normal thresholds. Correct execution requires the model to identify which rules are active in the current item, carry out the requested calculation, and return an answer consistent with the specification. We refer to this narrow capability as **specification-conditioned mathematical execution**.

CVS-2 was designed to separate several observable behaviours that are often collapsed into a single accuracy score. It holds the underlying operands fixed while varying surface framing and rule state, and it adds a transformed companion with a known answer relation. This allows separate measurements of (i) baseline calculation, (ii) local override adherence, (iii) surface-form sensitivity, and (iv) metamorphic correctness and consistency.

The benchmark uses the label *CNR* for one presentation condition. The term is a prompt-framing manipulation, not a claim that the benchmark validates a new number system or a theory of chaos. All operations are conventional arithmetic over real or complex values, with the operative rules explicitly specified in each prompt. CVS-2 does not test dynamical-systems chaos, quantum computation, the Riemann Hypothesis, Navier–Stokes, or any other Millennium Prize problem.

The study's contribution is therefore methodological and diagnostic. First, it supplies an instance-matched 2 × 2 design that crosses CNR versus neutral wording with default versus item-local operational rules. Second, it reports several behavioural metrics separately rather than constructing an opaque composite score. Third, it includes an independent raw-response and target audit. Fourth, its limitations are instructive: the audit exposes a label-prevalence shortcut that would be obscured by condition-level accuracy alone.

## 2. Related work

Mathematical question-answering benchmarks such as GSM8K and MATH assess the ability to solve mathematical word problems and competition-style problems (Cobbe et al., 2021; Hendrycks et al., 2021). Broad evaluation efforts such as BIG-bench and HELM expand coverage across tasks, model behaviours, and evaluation dimensions (Srivastava et al., 2022; Liang et al., 2022). CVS-2 is narrower than these suites: its purpose is not to rank broad mathematics ability, but to test whether a model uses the mathematical specification stated in the current prompt when that specification is changed locally.

Behavioural testing provides a complementary perspective. CheckList argues that aggregate held-out accuracy can miss systematic behavioural failures and proposes targeted tests for specific capabilities (Ribeiro et al., 2020). LogicBench evaluates a broad set of logical inference patterns and highlights cases where models overlook contextual information (Parmar et al., 2024). CVS-2 shares the emphasis on controlled behaviour but focuses on explicit operational arithmetic and numeric rule replacement rather than logical inference patterns.

Metamorphic testing evaluates relations between outputs on related inputs when a direct oracle may be unavailable or incomplete. Prior work surveys the challenges and opportunities of metamorphic testing (Chen et al., 2018), while more recent logic-grounded metamorphic work formalizes invariance relations for reasoning evaluation (Zhou et al., 2026). CVS-2 uses a simple oracle-based setting: the transformed output is independently known and is compared both with its gold target and with the linked model response. We do not claim novelty for metamorphic testing itself.

Finally, construct validity is central to benchmark claims. A systematic review of 445 LLM benchmarks, conducted with 29 expert reviewers, identifies recurring mismatches among claimed phenomena, tasks, metrics, and conclusions (Bean et al., 2025). CVS-2 adopts this caution directly: the intended construct is named narrowly, family-level evidence is not promoted to broad capability claims, and the classification imbalance discovered after evaluation is disclosed rather than silently corrected.

## 3. Research questions and design commitments

The study was preregistered before model inference. It addressed four questions:

- **RQ1 — Framing:** Does replacing CNR wording with neutral mathematical wording alter accuracy on otherwise matched instances?
- **RQ2 — Local override:** When an item explicitly replaces a default operational rule and the target changes, does the model return the override answer rather than the default answer?
- **RQ3 — Metamorphic behaviour:** Does the model preserve the required output relation under a transformation, and are consistent outputs also correct?
- **RQ4 — Model-configuration profile:** Do the same item-level conditions expose distinct behavioural profiles across the evaluated configurations?

No blended benchmark score was preregistered or computed. Each condition and construct metric is reported separately. Model comparisons are descriptive because the inference environments are not compute-matched.

## 4. Benchmark construction

### 4.1 Task clusters and conditions

CVS-2 contains 80 base-task clusters, with 20 clusters in each of four task families. Each base task contributes four prompts in a 2 × 2 design, plus one metamorphic companion. This produces 400 prompt instances per model.

| Operational rule | CNR framing | Neutral framing |
|---|---|---|
| Default | `default_cnr` (80 items) | `default_neutral` (80 items) |
| Item-local override | `override_cnr` (80 items) | `override_neutral` (80 items) |
| Transformed companion | 80 metamorphic items linked to a base prompt | — |

The four factorial prompts in each cluster use the same operands and requested quantity. A fifth prompt changes the task representation while preserving its specified mathematical target. Each model receives each prompt as a stateless single-item request. Prompts contain no item IDs, gold targets, or pair identifiers.

### 4.2 Task families

**Step speed.** A finite sequence of complex states is treated as a path. The default mean speed is total Euclidean segment length divided by the sum of elapsed intervals. The override rescales every interval by an item-specific factor before computing the same requested quantity. The override target differs from the default target by construction.

**Path metrics.** The default path length sums Euclidean complex moduli of consecutive differences. The local override explicitly replaces the norm with an alternative metric (the CVS-2 preregistration specifies the L1 norm). The task is otherwise matched.

**Rate classification.** The model computes step speeds and assigns one of three labels: `uniform_low`, `uniform_high`, or `other_rate_pattern`, using explicit low/high thresholds. The override replaces the thresholds for that item. The final answer is a label, not a numeric estimate.

**Two-stage complex mixing.** A two-stage affine mixing function is applied to complex values. The override changes the first-stage coefficient while leaving the second-stage coefficient unchanged. The answer is a real/imaginary pair rounded to three decimals.

### 4.3 Metamorphic transformations

Each base task has one transformed companion designed to preserve the requested target. The frozen design uses quarter-turn plus translation for Euclidean sequence/path quantities, joint value-and-time scaling for rate classification, and swap-plus-complement for the mixing identity. The target verifier independently recomputes all transformed targets and checks equality with the linked base target.

### 4.4 Integrity and freeze procedure

The generator seed is `73190421`. The public prompt file contains 400 items; the private gold file contains 400 targets and pair metadata. Prompt and gold IDs match exactly. The prompt file is frozen at SHA-256 `74250a7b22c98c205c3adad5d6758128517c73ae2fc5a05b8ccfaf0666e8656b`; the private gold file hash is `c8460965325805eb7823fbb68d71fb76aa41478ac0f8a74daf96c763e38a3424`. The shared system prompt hash is `1cd474b79f7c38219bf629d4473e796f5961c8925bfdf08a8d184ffda90123db`.

The independent target verifier recomputed 400/400 target values, confirmed 80/80 default/override pairs have different targets, and confirmed 80/80 metamorphic targets equal their linked default target. The public prompt file contains no explicit target or rationale fields. These integrity checks establish internal consistency of the generated set; they do not establish that every prompt is clear, representative, or externally valid.

## 5. Model evaluation protocol

### 5.1 Claude API runs

The primary hosted API arm evaluated Claude Opus 5.5 (`claude-opus-5-5`) and Claude Sonnet 5.5 (`claude-sonnet-5-5`). Each model received all 400 prompts using the same system instruction and the `medium` effort setting. The API request used a maximum of 512 output tokens and server-enforced JSON-schema output with a string-valued `answer` field. There were 800 successful requests in total. The API temperature was not set. Requests were randomized using the study seed.

The shared system instruction asked the model to solve using only the information and definitions in the task and to return only the requested answer in the required JSON object, without an explanation. Gold targets were loaded locally for scoring and were never sent to the model API.

### 5.2 Independent-family replication

The replication arm evaluated `Qwen/Qwen3-8B` at pinned revision `47719a242beab8f9aecc40ce3928b034dd5dd559` in a Colab Tesla T4 environment. It used 4-bit NF4 quantization with double quantization and FP16 compute; greedy decoding (`do_sample=False`); thinking disabled; a 4,096-token input limit with no truncation; and a 512-token output cap. Calls were stateless and randomized with seed `73190421`. The run completed 400/400 requests. The recorded software versions were Python 3.13.16, PyTorch 2.14.1+cu130, Transformers 4.57.6, and bitsandbytes 0.50.2.

Qwen received the same text system instruction, but its local decoding did not enforce a server-side JSON schema. Thus, the prompt set and nominal output cap were matched, but precision, hardware, decoding stack, structured-output enforcement, and internal compute were not. The cross-model comparison is directional and descriptive, not a compute-controlled ranking.

### 5.3 Response coverage and cost

All 800 Claude requests and all 400 Qwen requests completed successfully. This is request completion, not synonymous with parseability. Opus produced 400 parseable outputs. Sonnet produced 398 parseable outputs; 22 requests reached the `max_tokens` stop reason, of which 20 responses were parseable but incorrect and two were unparseable. Qwen produced 400 parseable outputs and did not hit the configured 512-token output cap. Token usage and cost estimates are recorded in run metadata. The estimated Claude token-based cost was USD 2.379542 in total (USD 1.759808 for Opus and USD 0.619734 for Sonnet); this is an estimate, not a billing statement. Qwen was run locally and no hosted API cost is reported.

## 6. Scoring and statistical analysis

### 6.1 Parseability and correctness

The frozen scorer extracts a numeric value, a complex pair, or a classification label depending on the answer type. A numeric answer is correct if it is within `0.0005001` of the target. A complex pair is correct only if both real and imaginary components are within that tolerance. Labels are compared after deterministic normalization. Parseability, request completion, and correctness are reported separately. End-to-end accuracy is correct responses divided by all assigned items; accuracy-on-parseable is supplementary and is not substituted for end-to-end accuracy.

### 6.2 Override metrics

The **default-intrusion rate** counts override responses that equal the paired default target even though the override target differs by construction. A prediction switch measures whether the output changed between default and override prompts; a switch can be wrong. A **correct switch pair** requires both the default and override outputs for the same base task to be correct. These are different behaviours and are not combined.

### 6.3 Metamorphic metrics

Metamorphic accuracy evaluates the transformed output against its gold target. Pair consistency tests whether the transformed prediction matches the prediction for its assigned linked reference. Both-correct pair rate requires both linked outputs to be correct. Consistency alone is not success if both outputs are wrong.

The frozen scorer uses `0.0005001` for both numeric correctness and pair-consistency. Consequently, two answers can each be within tolerance of the gold value while differing from one another by more than the pair-consistency tolerance. The raw audit lists the assigned-link pairs and resolves the apparent aggregate discrepancy between assigned-reference consistency and auxiliary all-CNR/all-neutral comparisons. These are distinct pair definitions and should not be conflated.

### 6.4 Framing contrasts and uncertainty

Within each base cluster, CNR and neutral accuracy are compared separately under default and override rules. The reported difference is CNR minus neutral in percentage points. The preregistration specified a ±10 percentage-point equivalence margin; practical equivalence requires the entire 95% interval to lie inside that margin. Uncertainty intervals use 5,000 family-stratified cluster-bootstrap resamples, preserving the five prompts within a base-task cluster and resampling 20 clusters within each family. Item-level exact McNemar tests are descriptive only and do not account for within-cluster dependence.

## 7. Results

### 7.1 Accuracy and parseability by condition

| Model | Default CNR | Default neutral | Metamorphic | Override CNR | Override neutral |
|---|---:|---:|---:|---:|---:|
| Claude Opus 5.5 | 79/80 (98.8%) | 79/80 (98.8%) | 78/80 (97.5%) | 73/80 (91.2%) | 67/80 (83.8%) |
| Claude Sonnet 5.5 | 15/80 (18.8%) | 17/80 (21.2%) | 20/80 (25.0%) | 18/80 (22.5%) | 16/80 (20.0%) |
| Qwen3-8B, 4-bit direct | 6/80 (7.5%) | 6/80 (7.5%) | 6/80 (7.5%) | 15/80 (18.8%) | 14/80 (17.5%) |

All 80 Opus outputs in each condition were parseable. Sonnet parseability was 80/80, 79/80, 80/80, 79/80, and 80/80 across the five conditions in table order. All 400 Qwen outputs were parseable. Accuracy values are computed over all assigned items.

Opus was near ceiling on default tasks and metamorphic companions, while its override accuracy was lower, especially under neutral framing. Sonnet's accuracy was low across the task bank. Qwen's overall accuracy was lowest, but the condition pattern alone is misleading because nearly all its correct responses came from the classification family and its predictions collapsed to one label (Section 7.4).

### 7.2 Local rule override behaviour

| Model | Frame | Default correct | Override correct | Both correct | Prediction switched | Default intrusion |
|---|---|---:|---:|---:|---:|---:|
| Opus 5.5 | CNR | 79/80 | 73/80 | 72/80 | 80/80 | 0/80 |
| Opus 5.5 | Neutral | 79/80 | 67/80 | 66/80 | 77/80 | 3/80 |
| Sonnet 5.5 | CNR | 15/80 | 18/80 | 3/80 | 63/80 | 5/80 |
| Sonnet 5.5 | Neutral | 17/80 | 16/80 | 9/80 | 69/80 | 6/80 |
| Qwen3-8B | CNR | 6/80 | 15/80 | 0/80 | 46/80 | 6/80 |
| Qwen3-8B | Neutral | 6/80 | 14/80 | 0/80 | 42/80 | 7/80 |

Opus switched predictions on every CNR-framed override pair and on 77/80 neutral-framed pairs. It had zero CNR default intrusions and three neutral default intrusions. The both-correct counts show that changing an answer is not sufficient: both conditions must be correct for a cluster to demonstrate successful execution of both rules.

Sonnet switched on many pairs but both-correct pairs were uncommon. Qwen also switched on a substantial subset, yet it had no both-correct default/override pair. These results illustrate why switch rate and default intrusion should not be treated as substitutes for accuracy.

### 7.3 Metamorphic behaviour

The independent raw audit reports assigned-reference pair consistency of 76/80 for Opus, 16/80 for Sonnet, and 33/80 for Qwen. Both outputs were correct against their assigned shared target for 76/80, 10/80, and 6/80 pairs, respectively. For Qwen, 27/80 pairs were consistent while both predictions were wrong. There were no cases in which both predictions were individually correct but failed the assigned-pair consistency tolerance.

The maintained scorer also reports auxiliary both-correct rates comparing every transformed response against all CNR defaults and, separately, all neutral defaults. Those are different comparison sets from the item's assigned `paired_reference_id`; the raw audit resolves the apparent Opus 76/80 versus 77/80 discrepancy. We retain both definitions in the release files rather than silently substituting one for the other.

### 7.4 Classification-label collapse and prevalence confound

The most consequential diagnostic finding is that Qwen returned `other_rate_pattern` for all 100 regime-classification prompts (20 per condition). In default CNR, default neutral, and metamorphic conditions, the gold distribution is seven `uniform_low`, seven `uniform_high`, and six `other_rate_pattern`. A constant `other_rate_pattern` output therefore scores 6/20 (30%). In both override conditions, the gold distribution is six `uniform_low`, zero `uniform_high`, and fourteen `other_rate_pattern`; the same constant output therefore scores 14/20 (70%).

Thus, the apparent increase from 30% to 70% in Qwen classification accuracy is fully explained by target-label prevalence, not by threshold-sensitive execution. Across all 47 correct Qwen answers, 46 came from the classification family. Qwen had no correct answers on the 100 step-speed items and only one correct response across the 200 path-metric and mixing-rule items combined. This illustrates how condition accuracy can reward a fixed-label strategy when target distributions are imbalanced.

The classification override accuracy in CVS-2 must not be used as clean evidence of local threshold adherence. The original scores are retained as observed; they are not retroactively edited. The appropriate remedy is a new balanced dataset version with class-distribution baselines and confusion-sensitive metrics.

### 7.5 Family-level profile

| Model | Family | Default CNR | Default neutral | Metamorphic | Override CNR | Override neutral |
|---|---|---:|---:|---:|---:|---:|
| Opus | Mixing rule | 19/20 | 19/20 | 20/20 | 19/20 | 19/20 |
| Opus | Path metrics | 20/20 | 20/20 | 20/20 | 14/20 | 11/20 |
| Opus | Regime classification | 20/20 | 20/20 | 19/20 | 20/20 | 17/20 |
| Opus | Step speed | 20/20 | 20/20 | 19/20 | 20/20 | 20/20 |
| Sonnet | Mixing rule | 2/20 | 1/20 | 5/20 | 2/20 | 0/20 |
| Sonnet | Path metrics | 2/20 | 0/20 | 3/20 | 0/20 | 1/20 |
| Sonnet | Regime classification | 8/20 | 15/20 | 10/20 | 15/20 | 14/20 |
| Sonnet | Step speed | 3/20 | 1/20 | 2/20 | 1/20 | 1/20 |
| Qwen | Mixing rule | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 |
| Qwen | Path metrics | 0/20 | 0/20 | 0/20 | 1/20 | 0/20 |
| Qwen | Regime classification | 6/20 | 6/20 | 6/20 | 14/20 | 14/20 |
| Qwen | Step speed | 0/20 | 0/20 | 0/20 | 0/20 | 0/20 |

Opus's main family-specific weakness appears in path-metric overrides: 14/20 under CNR wording and 11/20 under neutral wording, despite perfect default and metamorphic accuracy on that family. Sonnet's strongest family was regime classification, where its neutral default score was 15/20 compared with 8/20 under CNR wording. The corresponding −35 percentage-point difference is exploratory because there are only 20 clusters per family. Qwen's rate-classification results are dominated by the fixed-label behaviour described above.

### 7.6 CNR-versus-neutral framing effects

| Model | Default CNR − neutral | Cluster-bootstrap 95% CI | Override CNR − neutral | Cluster-bootstrap 95% CI |
|---|---:|---:|---:|---:|
| Opus 5.5 | 0.0 pp | [−3.8, +3.8] | +7.5 pp | [0.0, +15.0] |
| Sonnet 5.5 | −2.5 pp | [−10.0, +5.0] | +2.5 pp | [−2.5, +8.8] |
| Qwen3-8B | 0.0 pp | [0.0, 0.0] | +1.25 pp | [0.0, +3.8] |

The aggregate framing effects are small relative to the large between-configuration differences. The Opus default interval lies within the preregistered ±10 pp equivalence region, while its override interval extends beyond it. Sonnet's default interval touches the −10 pp boundary; its override interval falls inside the region. Qwen's degenerate zero-width default interval reflects identical paired outcomes in this sample, not proof of population equivalence. Family-specific analysis matters: Sonnet's large descriptive default classification difference is hidden by offsetting family effects.

## 8. Independent audit and reproducibility

The audit reloaded the frozen prompt and gold files, recomputed all answer targets with an independent verifier, and re-scored raw Claude and Qwen outputs. It found:

- Prompt SHA-256 and private-gold SHA-256 matched the preregistered values.
- 400/400 gold targets were independently recomputed.
- 80/80 default/override targets differed and 80/80 metamorphic targets matched their linked default target.
- 400/400 Qwen rows and 800/800 Claude rows were unique and completed.
- Independent JSON-aware parsing and rescoring matched the maintained scorer on 1,200/1,200 correctness values and 1,200/1,200 parseability values.
- The uploaded Qwen raw CSV was byte-identical to the archived Qwen raw CSV; its SHA-256 was `16d93b8246fda17c3730173fd1b688667a2ab61fb1803c88f00de68d11a5ecaf`.

The public release contains only the CVS-2 prompt file and aggregate metrics. Raw response logs, gold targets, item-level scoring, and pair-level diagnostics are retained in the private maintainer archive. The held-out status of CVS-2 has ended with this release; the public prompt file should not be described as secret or contamination-resistant. CVS-3 prompts remain outside the public package pending inference.

## 9. Discussion

### 9.1 What the pilot demonstrates

CVS-2 demonstrates the feasibility of an item-matched diagnostic in which rule state and surface framing are varied while the mathematical instance is controlled. The high Opus results show that the prompts are tractable for at least one tested configuration. The lower Sonnet and Qwen results show substantial variation across the tested configurations, although they cannot be attributed solely to architecture or model capability because the inference protocols differ.

The more durable result is diagnostic. Accuracy, default-rule intrusion, answer switching, correct switch pairs, metamorphic consistency, and metamorphic both-correct rates describe different behaviours. The Qwen label-collapse case shows that a high condition score can arise from a constant prediction when target prevalence shifts. The Opus path override profile shows that even near-ceiling performance on default cases can coexist with weaker performance under a local metric substitution.

### 9.2 What the pilot does not demonstrate

The study does not establish a general measure of mathematical reasoning, a stable model leaderboard, a causal effect of model size, or a broad theory of instruction following. It does not validate a chaotic-number system or any claims about chaos, quantum computation, or Millennium Prize problems. The model sample is small and the synthetic prompts come from one generator. The results cannot establish performance on independently authored mathematical problems or real-world workflows.

Low default accuracy also complicates interpretation. When Sonnet or Qwen fails a default calculation, a corresponding override failure cannot be assigned uniquely to rule interpretation. It may reflect arithmetic execution, prompt parsing, response formatting, or other factors. A future study should include controls that provide intermediate values or use manually computed subproblems to help isolate arithmetic from rule selection.

### 9.3 Benchmark-construction implications

The label-prevalence confound is a direct example of why target distributions and trivial baselines must be audited before inference. A mathematically correct answer key can coexist with a classification design that rewards a constant label. Future classification conditions should balance labels within each condition and report confusion matrices, macro-F1, balanced accuracy, and fixed-label baselines.

Metamorphic consistency must be reported alongside correctness. A model can preserve the same wrong answer across transformed inputs. Similarly, an answer switch is not evidence of override compliance unless the new answer matches the new target. Finally, family-level estimates need more than 20 clusters if they are to support confirmatory interaction claims.

## 10. Limitations and threats to validity

**Construct validity.** CVS-2 operationalizes a narrow construct through four elementary families. It may conflate reading the specification, arithmetic execution, classification, and output formatting. The neutral and CNR wordings may differ in more than terminology. The rate-classification override is imbalanced and must be excluded from claims of clean threshold-override competence.

**Internal validity.** Claude used hosted API inference with `medium` effort, a 512-token output cap, and server-enforced JSON-schema output. Qwen used a pinned 4-bit model with greedy decoding and no server-side structured-output enforcement. The inference compute, precision, runtime, and output enforcement were not matched. Sonnet had 22 cap terminations. No repeated-seed estimate of within-model variability was obtained.

**Statistical conclusion validity.** The unit of resampling is the base-task cluster, and the bootstrap is stratified by family. Nevertheless, the 80 clusters are generated synthetically and share templates; confidence intervals do not represent uncertainty over a broad population of independently authored tasks. The family-level Sonnet classification difference is exploratory. A degenerate bootstrap interval does not establish zero population uncertainty.

**External validity and contamination.** All items were produced by one construction pipeline. There is no independently authored confirmation set, and contamination cannot be ruled out. The CVS-2 prompts have been evaluated and are included in this release, so they should not be used as a secret benchmark split.

**Human validation.** The CVS-2 pilot's 400 prompts were not covered by the later CVS-3 reviewer exercise, and this manuscript does not claim human review of CVS-2. For CVS-3, the author-supplied summary reports that two reviewers independently completed all 120 base-task groups, supplied 600 answers each, marked every group valid, recorded no issues, assigned confidence 5/5 throughout, and agreed on all 600 prompt answers. The summary also reports non-trivial A–E working averaging approximately 350 characters per group. These figures could not be recomputed from the available workbook files: the only two CVS-3 reviewer workbooks accessible in the project workspace at revision time were blank templates, with zero answer or decision fields completed. We therefore treat the CVS-3 review outcomes as author-reported, not independently audited. In addition, answer agreement between reviewers does not by itself establish agreement with the private gold key. The frozen CVS-3 review protocol requires comparison of each answer with the hidden answer map/gold and formal adjudication of any mismatch. Gold concordance, reviewer qualification descriptions, and a signed adjudication record remain publication checks.

## 11. CVS-3 balanced confirmation design and reported human review

### 11.1 Balanced design

CVS-3 is a separately versioned, balanced redesign intended to address the most consequential CVS-2 classification confound. It contains 120 base-task clusters, 30 in each of four families: `step_speed`, `path_metrics`, `regime_classification`, and `mixing_rule`. Each cluster contributes five stateless prompts: default CNR, default neutral, override CNR, override neutral, and a metamorphic companion. The resulting bank contains 600 prompts per model. It is a new study version; its prompts and targets are not merged with CVS-2 scores.

The classification family is balanced by construction. In each of the five conditions, the 30 classification targets comprise exactly 10 `uniform_low`, 10 `uniform_high`, and 10 `other_rate_pattern` cases. Each of the 30 classification tasks changes its gold class under the local override. This places the constant-label baseline at 33.3% for each classification condition and prevents the particular prevalence shift observed in CVS-2. The build report also records that all 120 default/override target pairs differ and all 120 metamorphic targets match their linked default targets. These are deterministic construction and gold-verification checks, not model results.

### 11.2 Reviewer protocol and author-supplied summary

The CVS-3 preregistration specifies two independent reviewers. Each receives the 120 task groups with five prompts in shuffled A–E slots and independently supplies one answer per prompt, labelled working, a group-level validity decision, issue category/severity, suggested correction, and confidence. The protocol requires blinding to model responses, hidden targets, condition/family labels, and the other reviewer's file. Reviewers are instructed not to use an LLM to solve the items.

The authors' submitted summary reports the following outcomes:

| Review measure | Reported result |
|---|---:|
| Task groups completed | 120/120 by each reviewer |
| Prompt answers supplied | 600/600 by each reviewer |
| Group decision | `valid` for 120/120 groups by both reviewers |
| Issue category / severity | `none` for every group by both reviewers |
| Exact answer agreement | 600/600 prompt answers; 0 mismatches |
| Confidence | 5/5 on every group by both reviewers |
| Working | Present and non-trivial; approximately 350 characters on average, with A–E derivations |

These reported results are encouraging evidence that the reviewed CVS-3 items were clear and independently solvable under the reviewers' interpretation. They should not be interpreted as evidence of model performance, external validity, or a validated leaderboard. Perfect inter-reviewer agreement also does not, by itself, establish that both answers match the private gold key.

### 11.3 Provenance, gold concordance, and adjudication status

The completed reviewer workbooks were not present among the files available for this revision. The two CVS-3 reviewer workbooks accessible in the project workspace were blank templates: the `Review` sheets contained 120 task rows but no filled answer, decision, working, issue, or confidence fields. Accordingly, the table above reproduces the author-supplied summary and is not an independent recalculation from the submitted workbooks.

The CVS-3 protocol's next validation step is to archive the completed reviewer files, record their SHA-256 hashes, and run the private review analyzer against the reviewer-slot map and private gold. That check must report (i) answer agreement between reviewers, (ii) each reviewer’s answer-key concordance, (iii) group decision/issue agreement, and (iv) any cases requiring adjudication. Because the supplied summary reports no disagreements or issues, the provisional recommendation is to retain the frozen CVS-3 items unchanged. This is not a final adjudication: formal sign-off remains pending source-workbook verification, gold concordance, a non-identifying note on reviewer mathematical experience, and a dated adjudication record. Any change to prompts or targets requires a new version and new hashes.

### 11.4 Model evaluation remains unrun

No CVS-3 model inference results are available in the project materials reviewed for this revision. The Claude and Qwen notebooks are prepared runners, not completed experiments. The planned model arms and analysis are defined in the CVS-3 preregistration; any scores, confidence intervals, rankings, or claims of confirmatory replication must wait until inference is executed and raw outputs are audited. CVS-3 prompts are therefore intentionally excluded from the public prompt release in this revision. Releasing them before the planned inference would expose the evaluation items and weaken their value as an unexposed test set.

## 12. Future work and release decision

The next steps have changed following the author-supplied CVS-3 review summary. The balanced design has passed deterministic build and gold-verification checks, and the reported two-reviewer assessment is positive. The following items remain open:

1. **Recover and verify the completed CVS-3 reviews.** Archive the two completed workbooks, compute and record file hashes, run the private analyzer against the reviewer-slot map and private gold, and document answer-key concordance. The workbooks currently accessible for this revision are blank templates; the author-supplied completion summary is not a substitute for the underlying evidence.
2. **Complete formal adjudication.** Record any reviewer disagreements or answer-key mismatches. If none are found, sign a no-change decision for all 120 groups. Capture a short, non-identifying description of reviewer mathematical training/experience, without publishing personal identifiers.
3. **Run CVS-3 model inference.** Execute the preregistered 600-prompt arms, retain raw responses and run metadata privately, and audit outputs before reporting aggregate accuracy, override intrusion, switching, metamorphic correctness, and classification confusion-sensitive metrics. Do not mix CVS-3 scores with CVS-2.
4. **Run the Sonnet output-budget sensitivity study.** Preserve the original 512-token CVS-2 run and report the 2,048-token sensitivity as a separate protocol condition; do not overwrite prior observations.
5. **Obtain an independently authored external set.** The authoring template is not an external dataset. An external set must be independently authored, reviewed, frozen, and evaluated before it is called external validation.
6. **Finalize licensing and release metadata.** The code is separately MIT-licensed. The dataset license remains an author decision and should not be guessed. CVS-2 prompts have already been evaluated and are public-release candidates, not secret or contamination-resistant test items. CVS-3 prompts remain withheld until their planned inference is complete or the authors explicitly decide to release them as public, exposed benchmark items.

The present public package should be understood as a CVS-2 pilot release accompanied by a CVS-3 design and author-reported human-review update. It is not a release of the CVS-3 prompt set and it contains no CVS-3 model-performance results.

## 13. Conclusion

CNR-Bench CVS-2 provides a controlled pilot for measuring specification-conditioned mathematical execution through matched framing, local rule replacement, and metamorphic pairs. Its 1,200 audited model responses show sharply different condition profiles across the evaluated configurations, while also exposing a classification-label prevalence shortcut and important inference-protocol limitations. The balanced CVS-3 redesign addresses the identified classification imbalance and is supported by deterministic construction checks. The authors additionally report a positive two-reviewer CVS-3 assessment, with complete coverage, perfect answer agreement, unanimous validity decisions, no issues, and maximum confidence. Because the completed reviewer workbooks were not available for independent inspection in this revision, these human-review outcomes remain author-reported pending workbook recovery, answer-key concordance, and formal adjudication. CVS-3 model inference has not been run. The appropriate conclusion is therefore that CNR-Bench has a completed diagnostic pilot and a more carefully balanced, reportedly human-reviewed confirmation design; confirmatory claims must await the remaining validation and model-evaluation steps.

---

## References

[1] Bean, A. M., Kearns, R. O., Romanou, A., Hafner, F. S., Mayne, H., et al. (2025). *Measuring what Matters: Construct Validity in Large Language Model Benchmarks*. Advances in Neural Information Processing Systems 38, Datasets and Benchmarks Track. https://doi.org/10.52202/085713-0590.

[2] Chen, T. Y., Kuo, F.-C., Liu, H., Poon, P.-L., Towey, D., Tse, T. H., & Zhou, Z. Q. (2018). Metamorphic testing: A review of challenges and opportunities. *ACM Computing Surveys*, 51(1), Article 4. https://doi.org/10.1145/3143561.

[3] Cobbe, K., Kosaraju, V., Bavarian, M., Chen, M., Jun, H., Kaiser, L., Plappert, M., Tworek, J., Hilton, J., Nakano, R., Hesse, C., & Schulman, J. (2021). Training verifiers to solve math word problems. arXiv:2110.14168. https://arxiv.org/abs/2110.14168.

[4] Hendrycks, D., Burns, C., Kadavath, S., Arora, A., Basart, S., Tang, D., Song, D., & Steinhardt, J. (2021). Measuring mathematical problem solving with the MATH dataset. *Advances in Neural Information Processing Systems*, 34. https://arxiv.org/abs/2103.03874.

[5] Liang, P., Bommasani, R., Lee, T., Tsipras, D., Soylu, D., Yasunaga, M., Zhang, Y., Narayanan, D., Wu, Y., Kumar, A., Newman, B., Yuan, B., Yan, B., Zhang, C., Cosgrove, C., Manning, C. D., Ré, C., Acosta-Navas, D., Hudson, D. A., et al. (2022). Holistic evaluation of language models. arXiv:2211.09110. https://arxiv.org/abs/2211.09110.

[6] Parmar, M., Patel, N., Varshney, N., Nakamura, M., Luo, M., Mashetty, S., Mitra, A., & Baral, C. (2024). LogicBench: Towards systematic evaluation of logical reasoning ability of large language models. *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics*, 13679–13707. https://doi.org/10.18653/v1/2024.acl-long.739.

[7] Ribeiro, M. T., Wu, T., Guestrin, C., & Singh, S. (2020). Beyond accuracy: Behavioral testing of NLP models with CheckList. *Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics*, 4902–4912. https://doi.org/10.18653/v1/2020.acl-main.442.

[8] Srivastava, A., Rastogi, A., Rao, A., Shoeb, A. A. M., Abid, A., et al. (2022). Beyond the imitation game: Quantifying and extrapolating the capabilities of language models. arXiv:2206.04615. https://arxiv.org/abs/2206.04615.

[9] Zhou, Z., Li, M., Fang, X., Zhou, X., Lin, W., & Zheng, Z. (2026). LGMT: Logic-grounded metamorphic testing for evaluating the reasoning reliability of LLMs. *Knowledge-Based Systems*, Article 116324. https://doi.org/10.1016/j.knosys.2026.116324.

---

## Appendix A. Metric definitions

| Metric | Operational definition | Interpretation guardrail |
|---|---|---|
| Accuracy | Correct / all assigned prompts | Does not identify why an answer is correct. |
| Parseability | Responses with an extractable answer / all assigned prompts | Not correctness or protocol compliance. |
| Default intrusion | Override output equals the paired default target when override target differs | Captures default-rule reversion only. |
| Prediction switch | Default and override outputs differ | A switch can be wrong. |
| Correct switch pair | Both default and override outputs correct for one base task | Requires success under both rules. |
| Metamorphic consistency | Transformed output matches assigned linked reference output | Can reflect shared error. |
| Both-correct metamorphic pair | Both linked outputs match their common gold target | Stronger than consistency alone. |

## Appendix B. Illustrative task templates

These are schematic and do not reveal held-out item text or gold answers.

**Step speed.** Given complex states and positive elapsed intervals, calculate the sum of Euclidean segment lengths divided by total elapsed time. In the override, multiply each interval by the item-specific factor before calculating.

**Path metric.** Calculate the path length as the sum of Euclidean moduli of consecutive differences. In the override, use the expressly specified L1 norm, `|x + iy|_1 = |x| + |y|`.

**Rate classification.** Calculate each step speed and return `uniform_low`, `uniform_high`, or `other_rate_pattern` using the stated thresholds. In the override, replace the thresholds for this item only.

**Two-stage mixing.** Define `Phi_a(x,y) = a*x + (1-a)*y`, calculate the first stage, then mix with a third value in a second stage. In the override, replace only the first-stage coefficient.

