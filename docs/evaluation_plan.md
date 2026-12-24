# TrialLens AI — Evaluation Plan

## 1. Evaluation Objective

Evaluate the reliability of automated clinical trial
data integrity detection against manually annotated
reference labels.

## 2. Sampling Strategy

The evaluation will use stratified random sampling
to ensure adequate representation of flagged and
unflagged clinical trial records.

The final sample size and allocation will be determined
after expanding the dataset and implementing advanced
consistency rules.

Sampling procedures and random seeds will be documented
to support reproducibility.

## 3. Annotation Procedure

- Establish rule-specific annotation guidelines.
- Conduct a pilot annotation exercise.
- Refine ambiguous evaluation criteria.
- Separate development and final evaluation records.
- Review records independently of automated predictions.
- Record supporting evidence for each annotation.
- Obtain a second independent reviewer where feasible.

## 4. Performance Metrics

The evaluation will report:

- True positives
- False positives
- True negatives
- False negatives
- Precision
- Recall
- F1 score

Sampling weights and uncertainty estimates will be
considered when estimating population-level performance.

Uncertain and not-applicable annotations will be
reported separately.

## 5. Error Analysis

False positives and false negatives will be examined
to identify weaknesses in the validation engine.

Performance will also be analyzed by integrity
category and individual validation rule where
sufficient observations are available.

## 6. Limitations

Manual annotations may be affected by reviewer bias,
limited domain expertise, and ambiguous registry data.

The evaluation measures detection of defined registry
data integrity issues, rather than clinical accuracy
or regulatory compliance.

Results from the collected dataset may not generalize
to all registered clinical trials.