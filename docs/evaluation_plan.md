# TrialLens AI — Evaluation Plan and Results

> Version 1.0 | December 2026 | Completed Exploratory Evaluation

## 1. Evaluation Objective

Measure agreement between automated clinical trial
integrity detection and structured AI-assisted
reference annotations.

The evaluation investigates defined registry data
integrity conditions rather than clinical accuracy,
patient eligibility, or regulatory compliance.

## 2. Sampling Strategy

Stratified random sampling was used to obtain a
flag-enriched evaluation sample containing both
automatically flagged and unflagged clinical trials.

| Sampling Parameter | Value |
|---|---:|
| Source population | 2,998 |
| Automatically flagged records | 53 |
| Sampled unflagged records | 47 |
| Total evaluation sample | 100 |
| Random seed | 42 |
| Pilot records | 5 |
| Formal evaluation records | 95 |

The sample deliberately overrepresents flagged
records to support evaluation of positive cases.

It is not a simple random sample of the full dataset.

## 3. Annotation Procedure

Each clinical trial record was assessed against
nine deterministic validation rules.

The annotation workflow included:

1. Rule-specific annotation guidelines.
2. A five-record pilot exercise.
3. Structured AI-assisted evidence review.
4. Rule-level reference assessments.
5. Supporting annotation notes.
6. Separate storage of predictions and annotations.
7. Exclusion of pilot records from formal scoring.

Four reference labels were used:

| Label | Interpretation |
|---|---|
| ISSUE | Evidence supports the defined integrity concern |
| NO_ISSUE | Evidence does not support the concern |
| UNCERTAIN | Available evidence is insufficient or ambiguous |
| NOT_APPLICABLE | The validation rule does not apply |

Automated predictions were stored separately to
reduce direct prediction exposure.

Independent clinical expert annotation and
inter-annotator agreement were not obtained.

## 4. Formal Annotation Distribution

| Reference Label | Count |
|---|---:|
| ISSUE | 53 |
| NO_ISSUE | 386 |
| UNCERTAIN | 98 |
| NOT_APPLICABLE | 318 |
| Total | 855 |

The complete annotation exercise produced 900
rule-level assessments across 100 records.

After excluding five pilot records, 855 assessments
remained for formal evaluation.

The primary binary classification analysis included
439 assessable ISSUE and NO_ISSUE labels.

## 5. Statistical Metrics

The primary evaluation reports:

- True positives (TP)
- True negatives (TN)
- False positives (FP)
- False negatives (FN)
- Accuracy
- Precision
- Recall
- F1-score
- Specificity

The formulas are:

    Accuracy = (TP + TN) / (TP + TN + FP + FN)

    Precision = TP / (TP + FP)

    Recall = TP / (TP + FN)

    F1 = 2 * Precision * Recall / (Precision + Recall)

    Specificity = TN / (TN + FP)

Metrics with undefined denominators are reported
as undefined rather than assigned arbitrary values.

## 6. Baseline Evaluation Results

| Metric | Result |
|---|---:|
| True positives | 51 |
| True negatives | 386 |
| False positives | 0 |
| False negatives | 2 |
| Accuracy | 99.54% |
| Precision | 100.00% |
| Recall | 96.23% |
| F1-score | 98.08% |
| Specificity | 100.00% |

The original engine agreed with 437 of 439
assessable formal rule-level reference decisions.

These metrics describe agreement within the
assessable evaluation sample.

## 7. Baseline Rule-Level Analysis

| Rule | Assessed | TP | TN | FP | FN |
|---|---:|---:|---:|---:|---:|
| R001 | 37 | 29 | 8 | 0 | 0 |
| R002 | 8 | 0 | 8 | 0 | 0 |
| R003 | 5 | 0 | 5 | 0 | 0 |
| R004 | 95 | 22 | 73 | 0 | 0 |
| R005 | 95 | 0 | 93 | 0 | 2 |
| R006 | 40 | 0 | 40 | 0 | 0 |
| R007 | 74 | 0 | 74 | 0 | 0 |
| R008 | 73 | 0 | 73 | 0 | 0 |
| R009 | 12 | 0 | 12 | 0 | 0 |
| Total | 439 | 51 | 386 | 0 | 2 |

Six rules contained no positive reference examples.

Their negative-case agreement does not establish
positive-case detection performance.

## 8. Evaluation Coverage

| Coverage Metric | Result |
|---|---:|
| Assessable rule-level labels | 439 / 855 |
| Rule-level coverage | 51.35% |
| Assessable trial-level records | 72 / 95 |
| Trial-level coverage | 75.79% |

Uncertain and not-applicable assessments are
excluded from the primary rule-level metrics.

Trial-level evaluation uses aggregated reference
decisions and excludes records without a
determinable trial-level reference label.

Sampling-weighted estimates are exploratory and
conditional on assessable observations.

No formal population-level confidence interval
is established in this release.

## 9. Error Analysis

Both observed false negatives were associated
with R005, the missing eligibility criteria rule.

The affected records contained the placeholder:

    No eligibility criteria

The original engine treated this nonempty string
as present eligibility information.

This exposed a distinction between syntactic
completeness and semantic completeness.

## 10. Validation Engine Refinement

R005 was enhanced using normalized exact-match
placeholder detection.

The refinement handles known placeholder
expressions, capitalization differences,
whitespace, and trailing periods.

Eighteen eligibility regression tests were added.

The complete automated test suite contains
28 passing tests.

## 11. Post-Refinement Results

| Metric | Baseline | Refined |
|---|---:|---:|
| True positives | 51 | 53 |
| True negatives | 386 | 386 |
| False positives | 0 | 0 |
| False negatives | 2 | 0 |
| Accuracy | 99.54% | 100.00% |
| Precision | 100.00% | 100.00% |
| Recall | 96.23% | 100.00% |
| F1-score | 98.08% | 100.00% |
| Specificity | 100.00% | 100.00% |

The refined engine resolved both observed
false negatives on the original evaluation sample.

No additional disagreements were observed
among its 439 assessable reference labels.

The full-dataset screening count increased
from 53 to 55 potential integrity findings.

The number of unique flagged clinical trials
remained unchanged at 53.

## 12. Interpretation of Refined Performance

The refined engine was evaluated on the same
sample used to identify the original errors.

Consequently, 100% post-refinement agreement
does not establish independent validation or
generalizable 100% detection accuracy.

The original baseline remains preserved
as the pre-refinement evaluation result.

## 13. Reproducibility and Research Artifacts

The local evaluation workflow preserves
the source snapshot, evaluation sample,
reference annotations, automated predictions,
baseline results, and refined results.

Public aggregate artifacts are available in:

- [Baseline summary](../public_data/evaluation/evaluation_summary.json)
- [Baseline rule-level metrics](../public_data/evaluation/per_rule_metrics.csv)
- [Refined summary](../public_data/evaluation/refined_summary.json)
- [Baseline comparison](../public_data/evaluation/baseline_comparison.csv)

Full reproduction of the documented experiment
requires the preserved local evaluation artifacts.

## 14. Limitations and Future Validation

Important limitations include:

- AI-assisted reference review.
- Lack of independent clinical expert annotation.
- Potential reviewer and reference-label bias.
- Flag-enriched sampling.
- Excluded uncertain and non-applicable assessments.
- Limited positive examples for several rules.
- Reuse of the original sample for refinement.
- Limited generalizability.

Future evaluation should use independent reviewers,
inter-annotator agreement measurements,
held-out clinical trial samples, and appropriate
uncertainty estimates.

These results support exploratory software and
research evaluation rather than clinical validation.
