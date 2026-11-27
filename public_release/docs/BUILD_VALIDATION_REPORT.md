# CVS-2 pre-inference build validation

- Generated prompts: 400.
- Private gold rows: 400.
- Base-task clusters: 80 (20 per family).
- Conditions: 80 each in `default_cnr`, `default_neutral`, `override_cnr`, `override_neutral`, and `metamorphic`.
- Independently recomputed outputs: 400/400.
- Default-versus-override gold targets differ: 80/80.
- Metamorphic target equals paired default target: 80/80.
- Public prompt file contains no target or rationale fields.
- Blind review template contains 400 prompt rows.
- API and Qwen notebooks parse as valid Jupyter notebooks; ordinary Python cells parse with `ast`.
- Scorer smoke test passed: a perfect-answer fixture yields zero default intrusion, while a deliberately default-intruding fixture yields 100% intrusion and zero prediction-switch rate.
- Human-review summary script includes overall, family-level, and condition-level raw agreement and Cohen's kappa.

This validation is deterministic software/math validation only. No LLM inference was run, and no human review has yet been performed. Human review remains a required pre-publication gate.
