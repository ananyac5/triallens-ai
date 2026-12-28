
<div align="center">

<img src="assets/banner.svg" alt="TrialLens AI" width="100%">

<br>

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Application-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Tableau](https://img.shields.io/badge/Tableau-Analytics-E97627?style=flat-square)
![Tests](https://img.shields.io/badge/Tests-28_Passing-16856B?style=flat-square)
![Version](https://img.shields.io/badge/Version-1.0-087E99?style=flat-square)

**An end-to-end healthcare intelligence platform for clinical trial data integrity, explainable NLP, and reproducible research evaluation.**

[Live Application](https://triallens-ai.streamlit.app) ·
[Tableau Dashboard](https://public.tableau.com/app/profile/sai.ananya.chintalapati/viz/TrialLensAI-GlobalClinicalTrialIntelligence/TrialLensAIGlobalClinicalTrialIntelligence)

[Research](#research--evaluation) ·
[Architecture](#system-architecture) ·
[Application](#interactive-application) ·
[Quick Start](#quick-start)

</div>

---

## 01 / Research at a Glance

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/metrics-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/metrics-light.svg">
  <img alt="TrialLens AI research metrics" src="assets/metrics-light.svg" width="100%">
</picture>

TrialLens AI investigates the completeness, consistency, and interpretability of clinical trial registry information through automated data engineering, deterministic validation, natural language processing, and statistical analysis.

The project combines a normalized PostgreSQL database, an interactive analytics platform, and a structured research evaluation workflow to identify and investigate potential clinical trial reporting concerns.

### Research Focus

| Domain | Research Objective |
|---|---|
| Data Integrity | Identify missing, inconsistent, or potentially uninformative registry information |
| Recruitment | Explore clinical trial status and enrollment patterns |
| Eligibility | Investigate discrepancies between structured and textual age requirements |
| Geographic Intelligence | Analyze international clinical trial distribution |
| Statistical Evaluation | Measure detection performance and investigate observed errors |

The December 2026 research snapshot includes clinical trials discovered through searches for **breast cancer, Alzheimer's disease, and type 2 diabetes**.

---

## 02 / Interactive Application

TrialLens AI provides seven interactive analytical workspaces through a Streamlit web application.

<div align="center">

<a href="https://triallens-ai.streamlit.app">
  <img src="assets/overview.png" alt="TrialLens AI application overview" width="100%">
</a>

<sub>Clinical research landscape, recruitment patterns, and preliminary integrity findings.</sub>

</div>

<br>

<table>
<tr>
<td width="50%" valign="top" align="center">
  <strong>Geographic Intelligence</strong>
  <br><br>
  <a href="assets/geographic.png">
    <img src="assets/geographic.png" alt="Geographic intelligence dashboard" width="100%">
  </a>
  <br>
  <sub>International trial distribution and country-level analytics.</sub>
</td>
<td width="50%" valign="top" align="center">
  <strong>Eligibility Intelligence</strong>
  <br><br>
  <a href="assets/eligibility.png">
    <img src="assets/eligibility.png" alt="Eligibility intelligence dashboard" width="100%">
  </a>
  <br>
  <sub>Explainable NLP and structured-versus-textual age comparisons.</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top" align="center">
  <strong>Research Evaluation</strong>
  <br><br>
  <a href="assets/evaluation.png">
    <img src="assets/evaluation.png" alt="Research evaluation dashboard" width="100%">
  </a>
  <br>
  <sub>Baseline performance and post-refinement comparison.</sub>
</td>
<td width="50%" valign="top" align="center">
  <strong>Statistical Diagnostics</strong>
  <br><br>
  <a href="assets/evaluation-details.png">
    <img src="assets/evaluation-details.png" alt="Statistical diagnostics dashboard" width="100%">
  </a>
  <br>
  <sub>Confusion matrices, rule-level metrics, and evaluation coverage.</sub>
</td>
</tr>
</table>

<details>
<summary><strong>Explore all seven application workspaces</strong></summary>

<br>

| Workspace | Functionality |
|---|---|
| Overview | Dataset metrics and clinical research landscape |
| Trial Explorer | Interactive clinical trial record exploration |
| Data Integrity | Automated validation findings and reporting patterns |
| Geographic Intelligence | Global study distribution and country rankings |
| Enrollment Analytics | Enrollment and recruitment analysis |
| Eligibility Intelligence | NLP-based age discrepancy detection |
| Research Evaluation | Statistical metrics, coverage, and error analysis |

</details>

<div align="center">

[**Launch TrialLens AI**](https://triallens-ai.streamlit.app)

</div>

---

## 03 / System Architecture

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/architecture-light.svg">
  <img alt="TrialLens AI system architecture" src="assets/architecture-light.svg" width="100%">
</picture>

### Engineering Components

| Layer | Implementation |
|---|---|
| Data Acquisition | ClinicalTrials.gov REST API v2 |
| Data Processing | Automated extraction, cleaning, normalization, and deduplication |
| Database | Normalized PostgreSQL relational architecture |
| Validation | Nine deterministic data integrity rules |
| NLP | Rule-based age requirement information extraction |
| Evaluation | Structured reference annotation and statistical scoring |
| Visualization | Plotly, Matplotlib, Streamlit, and Tableau |
| Deployment | Streamlit Community Cloud |
| Quality Assurance | Pytest and GitHub Actions |

<details>
<summary><strong>PostgreSQL database schema</strong></summary>

<br>

| Table | Description |
|---|---|
| trials | Core clinical trial attributes |
| conditions | Medical condition information |
| trial_conditions | Trial-condition relationships |
| locations | Clinical study locations |
| interventions | Intervention records |
| trial_phases | Clinical trial phases |
| trial_search_conditions | Search-condition associations |
| integrity_findings | Automated integrity findings |

The database architecture supports relational joins, structured SQL analysis, and sanitized analytical exports for public visualization.

</details>

---

## 04 / Clinical Trial Data Integrity

The validation engine screens clinical trial records using nine deterministic rules covering completeness, clarity, consistency, and validity.

### Current Findings

| Potential Reporting Concern | Findings |
|---|---:|
| Missing stopping reason | 29 |
| Missing enrollment information | 24 |
| Missing or placeholder eligibility criteria | 2 |
| **Total findings** | **55** |

Across 2,998 unique trials, the engine identified **55 potential findings across 53 clinical trials**, corresponding to a flagged trial rate of approximately 1.77%.

These findings identify records for further review rather than establish confirmed reporting errors.

<details>
<summary><strong>View the nine validation rules</strong></summary>

<br>

| Rule | Validation Check |
|---|---|
| R001 | Missing reason for stopping a trial |
| R002 | Potentially uninformative stopping reason |
| R003 | Recruiting trial without listed locations |
| R004 | Missing enrollment information |
| R005 | Missing, empty, or placeholder eligibility criteria |
| R006 | Minimum age exceeds maximum age |
| R007 | Completion date precedes start date |
| R008 | Negative enrollment count |
| R009 | Withdrawn trial with positive actual enrollment |

The engine supports missing-value detection, age-unit normalization, partial-date interpretation, and normalized placeholder matching.

</details>

---

## 05 / Explainable Natural Language Processing

The eligibility intelligence module investigates potential discrepancies between structured registry age requirements and written inclusion criteria.

| NLP Result | Value |
|---|---:|
| Clinical trial records analyzed | 2,998 |
| Potential discrepancies | 31 |
| Unique trials flagged | 29 |
| NLP flagged trial rate | 0.97% |

### Analytical Workflow

1. Extract written inclusion criteria.
2. Identify explicit age-related language.
3. Extract candidate numerical age boundaries.
4. Compare against structured registry fields.
5. Flag potential discrepancies for further review.

The module uses regular expressions, text normalization, contextual filtering, and rule-based information extraction.

The 31 NLP findings are unvalidated discrepancy candidates and are reported separately from the deterministic integrity findings.

---

## 06 / Research & Evaluation

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/research-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/research-light.svg">
  <img alt="Baseline research evaluation results" src="assets/research-light.svg" width="100%">
</picture>

### Experimental Design

A structured, AI-assisted reference review was conducted using a flag-enriched sample of 100 clinical trial records.

| Evaluation Component | Count |
|---|---:|
| Reviewed clinical trials | 100 |
| Pilot records | 5 |
| Formal evaluation records | 95 |
| Total rule-level assessments | 900 |
| Formal rule-level assessments | 855 |
| Assessable formal labels | 439 |

Reference annotations used four categories: `ISSUE`, `NO_ISSUE`, `UNCERTAIN`, and `NOT_APPLICABLE`.

Pilot records, uncertain assessments, and non-applicable assessments were excluded from the primary performance calculations as appropriate.

### Baseline vs. Refined Engine

| Metric | Baseline | Post-Refinement |
|---|---:|---:|
| Accuracy | 99.54% | 100.00% |
| Precision | 100.00% | 100.00% |
| Recall | 96.23% | 100.00% |
| F1-score | 98.08% | 100.00% |
| True positives | 51 | 53 |
| True negatives | 386 | 386 |
| False positives | 0 | 0 |
| False negatives | 2 | 0 |

### Error Analysis

The baseline engine missed two eligibility reporting concerns because the records contained a nonempty placeholder:

> No eligibility criteria

The original rule detected missing and empty values but did not recognize semantically uninformative placeholder text.

R005 was subsequently refined using normalized exact-match placeholder detection, supported by 18 dedicated regression tests.

Both observed false negatives were resolved without introducing additional disagreements among the original assessable labels.

### Evaluation Coverage

| Assessment Level | Coverage |
|---|---:|
| Rule-level coverage | 51.35% |
| Trial-level coverage | 75.79% |

> **Research interpretation:** These results are based on AI-assisted reference annotations, not independent clinical expert validation. Post-refinement performance was measured on the same sample used for error analysis and does not establish generalizable 100% accuracy. Six validation rules lacked positive reference examples.

<details>
<summary><strong>Statistical foundations</strong></summary>

<br>

The primary evaluation uses binary classification metrics calculated from assessable rule-level reference decisions.

| Metric | Formula |
|---|---|
| Accuracy | (TP + TN) / (TP + TN + FP + FN) |
| Precision | TP / (TP + FP) |
| Recall | TP / (TP + FN) |
| F1-score | 2 × Precision × Recall / (Precision + Recall) |
| Specificity | TN / (TN + FP) |

The baseline confusion matrix contains 51 true positives, 386 true negatives, zero false positives, and two false negatives.

Performance metrics are conditional on assessable reference labels. Exploratory population-weighted estimates should not be interpreted as independently validated population performance.

</details>

### Research Documentation

- [Research Methodology](docs/research_methodology.md)
- [Evaluation Plan](docs/evaluation_plan.md)
- [Annotation Guidelines](docs/annotation_guidelines.md)
- [Aggregate Evaluation Results](public_data/evaluation/)

---

## 07 / Geographic & Business Intelligence

The geographic intelligence component explores the global distribution of registered clinical trial locations.

| Geographic Metric | Value |
|---|---:|
| Countries represented | 100 |
| Listed study locations | 33,109 |
| Trials with location information | 2,756 |

A complementary Tableau Public dashboard provides interactive geographic visualization and country-level trial rankings.

<div align="center">

[**Explore Global Clinical Trial Intelligence on Tableau**](https://public.tableau.com/app/profile/sai.ananya.chintalapati/viz/TrialLensAI-GlobalClinicalTrialIntelligence/TrialLensAIGlobalClinicalTrialIntelligence)

</div>

A clinical trial can operate in multiple countries, so country-level trial counts are not mutually exclusive. Geographic presence alone does not establish patient accessibility.

---

## 08 / Engineering Validation

<div align="center">

![Validation](https://img.shields.io/badge/Core_Validation-4_Passing-087E99?style=for-the-badge)
![NLP](https://img.shields.io/badge/NLP-6_Passing-087E99?style=for-the-badge)
![Regression](https://img.shields.io/badge/Regression-18_Passing-087E99?style=for-the-badge)

</div>

The automated test suite covers deterministic validation, NLP information extraction, age normalization, date consistency, eligibility placeholder detection, and regression protection.

| Test Suite | Passing Tests |
|---|---:|
| Core validation | 4 |
| NLP analysis | 6 |
| Eligibility regression | 18 |
| **Total** | **28** |

Run the test suite:

```bash
python -m pytest -v
```

GitHub Actions supports continuous integration and automated testing.

Software tests establish expected implementation behavior rather than independent clinical validity.

---

## 09 / Technology Stack

<div align="center">

<img src="https://skillicons.dev/icons?i=python,postgres,git,github,githubactions&theme=light" alt="Core engineering technologies">

</div>

<br>

| Domain | Technologies |
|---|---|
| Programming | Python 3.13 |
| Data Engineering | Pandas, Requests, REST APIs, JSON, CSV |
| Database Engineering | PostgreSQL, SQL, Psycopg |
| Natural Language Processing | Regular expressions, contextual information extraction |
| Statistical Analysis | Confusion matrices, classification metrics, error analysis |
| Data Visualization | Plotly, Matplotlib |
| Application Development | Streamlit |
| Business Intelligence | Tableau |
| Software Testing | Pytest |
| CI/CD | GitHub Actions |
| Cloud Deployment | Streamlit Community Cloud |

---

## 10 / Repository Structure

<details>
<summary><strong>View repository organization</strong></summary>

<br>

```text
triallens-ai/
│
├── main.py
├── data_collection.py
├── data_processing.py
├── data_validation.py
├── database.py
├── nlp_analysis.py
│
├── evaluation.py
├── annotation_app.py
├── score_evaluation.py
├── score_refined.py
│
├── app.py
├── export_public_data.py
├── sanitize_public_data.py
├── visualizations.py
│
├── test_validation.py
├── test_nlp.py
├── test_eligibility.py
│
├── assets/
├── docs/
├── public_data/
│   └── evaluation/
├── visualizations/
├── .github/
│   └── workflows/
│
├── requirements.txt
├── README.md
└── .gitignore
```

</details>

---

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/ananyac5/triallens-ai.git
cd triallens-ai
```

### 2. Configure the Python environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 3. Launch the interactive application

```bash
streamlit run app.py
```

The public snapshot allows the application to run without collecting new clinical trial data or connecting to a local PostgreSQL database.

<details>
<summary><strong>Full data engineering and research workflow</strong></summary>

<br>

After configuring PostgreSQL and the required database connection settings, the full data engineering pipeline can be executed using:

```bash
python main.py
```

The pipeline collects, processes, validates, and stores clinical trial data while preserving timestamped research snapshots.

The local annotation workspace can be launched using:

```bash
streamlit run annotation_app.py
```

Research evaluation scripts include:

```text
evaluation.py
score_evaluation.py
score_refined.py
```

Scoring requires the corresponding frozen snapshots, predictions, and completed reference annotations.

The original evaluation sample and baseline must be preserved when comparing baseline and refined performance.

Raw research snapshots and full reference annotations are retained locally. Aggregate research results are available in the public repository.

</details>

---

## Research Limitations

TrialLens AI is an independent research and educational prototype.

- The dataset is a search-based sample rather than a representative sample of all clinical trials.
- Reference annotations were AI-assisted and not independently validated by clinical experts.
- The evaluation sample deliberately overrepresents automatically flagged records.
- Uncertain and non-applicable labels are excluded from primary performance metrics.
- Post-refinement results reuse the original evaluation sample.
- NLP discrepancy candidates require further validation.
- Missing registry information does not necessarily establish inaccurate reporting.
- The current NLP system is rule-based and does not use a trained predictive machine learning model.
- Geographic trial presence is not equivalent to patient accessibility.

The platform does not provide medical advice, determine patient eligibility, or establish regulatory noncompliance.

---

## Data Source

**ClinicalTrials.gov API v2**

https://clinicaltrials.gov/data-api/api

The project uses publicly available clinical trial registry information.

Public analytical datasets are reduced and sanitized to limit unnecessary exposure of contact information and unrestricted eligibility text.

Raw research data, private reference annotations, and database credentials are not intended for public redistribution.

---

## Future Research Directions

- Independent clinical expert validation
- Held-out evaluation datasets
- Inter-annotator agreement analysis
- Expanded medical condition coverage
- Longitudinal clinical trial registry monitoring
- Recruitment risk modeling
- Advanced NLP and machine learning
- Retrieval-augmented clinical trial information exploration

---

<div align="center">

### Sai Ananya Chintalapati

**Statistics and Data Science | The University of Texas at Austin**

Independent Healthcare Data Science & AI Research Project

[GitHub](https://github.com/ananyac5) ·
[Live Application](https://triallens-ai.streamlit.app)

<br>

<img src="https://img.shields.io/badge/TRIALLENS_AI-RESEARCH_%26_INTELLIGENCE-102A43?style=for-the-badge" alt="TrialLens AI">

*Advancing clinical research transparency through data engineering, computational analysis, and reproducible evaluation.*

</div>
