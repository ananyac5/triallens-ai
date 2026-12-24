# TrialLens AI — Annotation Guidelines

## 1. Purpose

These guidelines establish a standardized methodology
for manually reviewing clinical trial records and
evaluating automated data integrity detection.

## 2. Unit of Annotation

Each clinical trial is identified by its unique NCT ID.

Annotations are assigned to individual evaluation
criteria within a clinical trial record. A single
trial may contain multiple integrity issues.

## 3. Integrity Categories

- Completeness: Missing expected information.
- Consistency: Contradictions between data fields.
- Validity: Violations of established data constraints.
- Clarity: Ambiguous or insufficiently descriptive
  information.
- Timeliness: Potentially outdated information based
  on documented evaluation criteria.

## 4. Annotation Labels

- ISSUE: Evidence supports a defined integrity issue.
- NO_ISSUE: No issue is identified for the criterion.
- UNCERTAIN: Evidence is insufficient for classification.
- NOT_APPLICABLE: The criterion does not apply.

## 5. Annotation Principles

1. Evaluate information within its clinical trial context.
2. Do not automatically classify missing values as errors.
3. Consider study type, status, and field applicability.
4. Record evidence supporting each annotation.
5. Avoid unsupported assumptions about clinical outcomes.
6. Do not infer regulatory violations without sufficient
   evidence and applicable reporting requirements.
7. Document uncertainty rather than forcing a classification.
8. Perform manual review without viewing automated
   predictions whenever possible.

## 6. Annotation Reliability

Annotation criteria will be defined before formal
evaluation begins.

A pilot annotation exercise will be conducted to identify
ambiguities and refine the guidelines.

Where feasible, a second independent annotator will
review a subset of records to assess agreement.

All guideline revisions will be documented.