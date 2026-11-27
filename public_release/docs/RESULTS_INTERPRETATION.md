# Results interpretation and caveats

The condition-level scores in `results/condition_metrics.csv` are recalculated from the private raw response archives with the frozen scorer. They must be read with the construct, family, and paired tables.

- **Default intrusion** is not general override error; it is an override answer that matches the corresponding default gold answer when the override target differs.
- **Prediction switch** only means the output changed. It may be wrong.
- **Correct switch pair** requires both default and override answers to be correct for the same base task.
- **Metamorphic consistency** does not guarantee correctness. The Qwen run had 33/80 assigned-reference consistent pairs but only 6/80 both-correct pairs.
- Qwen produced `other_rate_pattern` on every classification item; the default gold prevalence was 6/20 and the override prevalence 14/20. Do not use its apparent classification-accuracy increase as evidence of threshold sensitivity.
- The Opus/Sonnet API runs and quantized local Qwen run were not compute-matched.
- The Sonnet 2,048-token follow-up notebook was prepared but not executed.
- CVS-3 was built and software-validated but not human-reviewed or evaluated with models in the saved status record.
