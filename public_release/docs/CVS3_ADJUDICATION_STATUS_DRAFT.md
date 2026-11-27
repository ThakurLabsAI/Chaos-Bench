# CVS-3 provisional human-review adjudication record

**Record status:** DRAFT - not a signed final adjudication  
**Benchmark version:** CVS-3 v1.0  
**Date prepared:** 27 November 2026

## 1. Scope

This record concerns the 120 base-task groups (600 prompt variants) in the balanced CVS-3 design. It does not amend or replace the frozen CVS-3 preregistration, the build report, or the private gold key.

## 2. Reported independent review outcomes

Based on the written review summary supplied by the authors:

- Reviewer 1: 120/120 groups completed; 600/600 prompt answers supplied; all 120 groups marked `valid`; issue category/severity `none` throughout; confidence 5/5 throughout.
- Reviewer 2: same reported coverage and group-level decisions.
- Answer-level agreement: 600/600 exact matches, with zero reported mismatches.
- Working: present and non-trivial, with approximately 350 characters on average and A-E labelled derivations.

## 3. Provisional adjudication recommendation

On the reported summary alone, there are no reported reviewer disagreements, issue flags, or repair requests. The provisional recommendation is therefore **retain all 120 CVS-3 base-task groups unchanged**, subject to the verification gates below. This is not a claim that the hidden gold has been independently confirmed by the reviewers.

## 4. Evidence and verification status

The two CVS-3 spreadsheet files accessible in the current project workspace are blank review templates. They contain the 120 review rows and prompt slots, but all reviewer-entered answer and decision fields are empty. The completed submissions referenced in the supplied summary were not available for inspection during preparation of this draft.

The following items must be completed before this record can be finalized:

1. Attach and archive the actual completed reviewer 1 and reviewer 2 workbooks.
2. Record each workbook's SHA-256 digest and confirm 120/120 populated task rows and 600/600 answer slots.
3. Run the frozen private review analyzer using the correct CVS-3 private slot map and gold key.
4. Confirm that both reviewers' answers agree with the private gold targets, not only with one another.
5. Review any mismatches, flagged issues, or non-valid judgments; record item IDs and final decisions in the private adjudication log.
6. Obtain a non-identifying description of each reviewer's relevant mathematical training or experience and confirmation that the review was independent and followed the no-LLM protocol.
7. Complete the sign-off fields below.

## 5. Provisional decision table

| Decision item | Current status |
|---|---|
| Inter-reviewer answer agreement | Reported complete (600/600) |
| Group-level validity agreement | Reported complete (120/120 valid by both) |
| Issue/severity agreement | Reported none across all groups |
| Gold-key concordance | Pending private analyzer |
| Formal item-by-item adjudication | Pending source workbook verification |
| Prompt/gold changes | None reported; do not change frozen files without a new version |
| CVS-3 model inference | Not run |

## 6. Sign-off (complete only after evidence verification)

- Reviewer workbook hashes archived: ______________________________
- Private analyzer report path/hash: _______________________________
- Gold-concordance result: _________________________________________
- Adjudication decision: retain unchanged / revise (specify new version)
- Adjudicator and date: ____________________________________________
- Reviewer expertise note stored privately: yes / no

**Important:** Do not publish reviewer names, contact information, or raw reviewer worksheets in the public GitHub/Hugging Face package. Publish only a de-identified aggregate report after verification and consent/ethics requirements have been checked.
