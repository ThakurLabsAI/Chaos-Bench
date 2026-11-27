# Publishing guide: GitHub and Hugging Face

## GitHub repository

1. Extract the contents of `public_release/` from `CNR_Bench_CVS2_GITHUB_HF_RELEASE.zip`.
2. Create a public GitHub repository and upload the extracted contents at its root.
3. Review `.gitignore` and confirm no private key, raw response, checkpoint, or item-level score file has been staged.
4. The code is MIT-licensed in `LICENSE`; dataset terms are separate in `LICENSE-DATA.md`.

## Hugging Face dataset repository

1. Create a Dataset repository on Hugging Face.
2. Upload the contents of the `huggingface_dataset/` directory at the repository root. Its `README.md` contains Hub YAML metadata.
3. Keep the dataset license metadata as `other` until the authors make and record a formal data-license decision.
4. Do not upload the private maintainer ZIP, gold key, raw responses, response checkpoints, item-level predictions, or pair-level audit files.

## Release boundary

The CVS-2 prompt bank has already been evaluated and is now public; do not call it a hidden or contamination-resistant benchmark split. The private maintainer bundle is for local reproducibility and must never be uploaded to either destination.
