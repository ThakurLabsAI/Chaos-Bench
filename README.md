[![GitHub](https://img.shields.io/badge/GitHub-Repo-black?logo=github)](https://github.com/ThakurLabsAI/Chaos-Bench)
[![Hugging Face](https://img.shields.io/badge/🤗%20Hugging%20Face-Dataset-yellow)](https://huggingface.co/datasets/ThakurLabsAI/Chaos-Bench)

# CNR-Bench

**Release:** 0.2.0-alpha (27 November 2026)  
**Construct:** Specification-conditioned mathematical execution

CNR-Bench is a controlled diagnostic study of whether language models can execute explicit operational mathematical rules, honor item-local overrides, and preserve selected output relations under matched transformations. The “CNR” label is a **prompt-framing manipulation only**; it does not validate any proposed chaotic-number theory.

---

## 🤗 Hugging Face Dataset

[![HF Dataset](https://img.shields.io/badge/🤗%20Hugging%20Face-Dataset-yellow)](https://huggingface.co/datasets/ThakurLabsAI/Chaos-Bench)

Public prompts + aggregate results are also available on Hugging Face:  
→ [https://huggingface.co/datasets/ThakurLabsAI/Chaos-Bench](https://huggingface.co/datasets/ThakurLabsAI/Chaos-Bench)

## Current status

### CVS-2 — completed diagnostic pilot (public)
- 80 base-task clusters × 4 task families → **400 prompts**
- Models evaluated: Claude Opus 5.5, Claude Sonnet 5.5, Qwen3-8B (4-bit NF4)
- Independent audit recomputed 400/400 targets and 1,200/1,200 correctness & parseability values
- Prompts are now public research artifacts and **must not** be described as a hidden or contamination-resistant test split
- Important caveat: the rate-classification override condition is imbalanced; Qwen’s apparent large gain is an artifact of label prevalence and must not be interpreted as override competence

### CVS-3 — balanced confirmation design (withheld)
- 120 clusters / 600 prompts, classification labels balanced 10/10/10 per condition
- Deterministic build & gold checks passed
- Authors report dual independent review (perfect answer agreement, all valid, confidence 5/5)
- **Provenance note:** completed reviewer workbooks were not available for independent verification in the release workspace; reported statistics are author-supplied
- Reviewer-to-gold concordance, formal adjudication, and model inference remain pending
- CVS-3 prompts and private gold are intentionally excluded from this release

---

## Repository layout

| Path | Contents |
|------|----------|
| `data/prompts_PUBLIC.jsonl` | CVS-2 public prompts (400 rows) |
| `src/` | Frozen CVS-2 scorer + response combiner |
| `notebooks/` | Claude API and Qwen Colab runners |
| `results/` | Aggregate-only metrics (condition, family, construct, paired effects) |
| `paper/` | Revised manuscript (Markdown, DOCX, PDF) |
| `docs/` | Preregistration, protocols, validation reports, release notes |
| `figures/` | Design & results figures |
| `huggingface_dataset/` | Pre-packaged files for the Hugging Face dataset repo |
| `tests/` | Unit tests for the scorer |

---

## Quick start

```bash
# Inspect public prompts
head -n 3 data/prompts_PUBLIC.jsonl

# View aggregate results
cat results/condition_metrics.csv
cat results/construct_metrics.csv
