# TrialLens AI — Research Methodology

> Version 1.0 | December 2026 | Independent Research Prototype

## 1. Research Objective

TrialLens AI investigates the completeness, consistency,
and interpretability of publicly available clinical trial
registry information through automated data engineering,
deterministic validation, natural language processing,
and statistical evaluation.

## 2. Research Questions

| ID | Research Question | Status |
|---|---|---|
| RQ1 | What types of potential data integrity issues occur in clinical trial records? | Investigated |
| RQ2 | How does the frequency of these issues vary across medical conditions, study types, and recruitment statuses? | Exploratory analysis |
| RQ3 | How closely do automated validation rules agree with structured reference review? | Evaluated |
| RQ4 | Can NLP and large language models improve semantic inconsistency detection? | Partially explored through rule-based NLP; comparative evaluation remains future work |

## 3. Research Scope

The study uses publicly available ClinicalTrials.gov
registry records discovered through searches for:

- Breast cancer
- Alzheimer's disease
- Type 2 diabetes

No private patient records are used.

The December 2026 dataset contains:

| Metric | Count |
|---|---:|
| Collected records | 3,000 |
| Unique clinical trials | 2,998 |
| Study location records | 33,109 |
| Intervention records | 5,517 |
| Search-condition associations | 3,000 |

The dataset is search-based and is not representative
of all registered clinical trials.

## 4. Research Design

The project follows a quantitative, observational
research design involving:

1. Automated data acquisition.
2. Data cleaning and standardization.
3. Relational PostgreSQL storage.
4. Deterministic integrity detection.
5. Rule-based NLP eligibility analysis.
6. Structured AI-assisted reference annotation.
7. Statistical performance evaluation.
8. Error analysis and rule refinement.
9. Interactive research visualization.

The project does not establish causal relationships
between reporting quality and clinical trial outcomes.

## 5. Deterministic Integrity Detection

Nine validation rules investigate potential problems
in registry completeness, clarity, consistency,
and validity.

The original engine identified 53 potential findings.

Following error analysis and refinement, the updated
engine identified 55 potential findings across
53 unique clinical trials.

Automated findings are screening candidates rather
than confirmed reporting errors or regulatory violations.

## 6. Natural Language Processing

The eligibility intelligence module uses rule-based
information extraction to compare explicit textual
age requirements against structured registry fields.

The module identified 31 potential discrepancies
across 29 unique clinical trials.

These candidates are reported separately from the
deterministic integrity findings and have not been
independently validated.

No trained predictive machine learning model or
LLM-based detection comparison was implemented
in this release.

## 7. Reference Evaluation

A flag-enriched sample of 100 clinical trials was
selected using stratified random sampling.

Five records were designated as pilot records.
The remaining 95 records formed the formal
evaluation sample.

Each record was assessed against nine validation rules.

Reference annotations were produced through structured,
AI-assisted review using predefined annotation guidelines.

The reference labels are not independent clinical
expert ground truth.

Of 855 formal rule-level assessments, 439 were
eligible for primary binary classification scoring.

See [Evaluation Plan and Results](evaluation_plan.md)
for the sampling design, statistical results,
and error analysis.

## 8. Reproducibility

The project preserves:

- Timestamped source data snapshots.
- Original evaluation sample and predictions.
- Structured reference annotations.
- Baseline evaluation results.
- Refined evaluation results.
- Automated regression tests.
- Aggregate public research summaries.

Raw snapshots and full annotation files are retained
locally. The public repository includes sanitized
analytical data and aggregate evaluation results.

Full reproduction of the original experiment requires
access to the corresponding frozen research artifacts.

## 9. Responsible Data Handling

The public application uses reduced and sanitized
analytical snapshots generated from PostgreSQL.

Study contact information, database credentials,
and unnecessary raw registry text are not intended
for public redistribution.

## 10. Research Limitations

- Search-based dataset selection.
- Limited medical condition coverage.
- Flag-enriched evaluation sampling.
- AI-assisted reference annotations.
- No independent clinical expert validation.
- Incomplete assessment coverage.
- Limited positive examples for several rules.
- Post-refinement evaluation on the original sample.
- Unvalidated NLP discrepancy candidates.
- No causal inference or clinical outcome prediction.

## 11. Future Research

Future work may include independent expert annotation,
held-out evaluation, inter-annotator agreement,
expanded condition coverage, longitudinal monitoring,
predictive modeling, and comparative NLP evaluation.

TrialLens AI is intended for research and educational
purposes and does not provide medical advice or
determine patient eligibility.
