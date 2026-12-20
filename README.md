# TrialLens AI

### Clinical Trial Data Integrity and Healthcare Intelligence Platform

**Status:** Active Development | v0.1

## Overview

TrialLens AI is an independent healthcare data science and AI project designed to investigate clinical trial data integrity, recruitment challenges, and accessibility barriers using publicly available clinical trial data.

The project aims to improve the understanding of clinical trial reporting and participation barriers through automated data engineering, statistical analysis, machine learning, and artificial intelligence.

## Motivation

Clinical trials are essential to medical innovation and drug development. However, incomplete reporting, ambiguous eligibility criteria, recruitment difficulties, and geographic barriers can complicate clinical trial participation and research.

TrialLens AI explores how data science and artificial intelligence can help identify and better understand these challenges.

## Current Features

- ClinicalTrials.gov REST API integration
- Automated multi-condition clinical trial searches
- API pagination and exception handling
- End-to-end ETL pipeline
- Standardized clinical trial data extraction
- Data cleaning and deduplication
- Exploratory data analysis
- Rule-based data integrity detection
- Automated CSV and JSON exports
- Statistical data visualization
- Synthetic-data validation tests
- Modular Python architecture

## Preliminary Results

Initial development results, December 2026:

| Metric | Result |
|---|---:|
| Clinical trial records collected | 900 |
| Unique clinical trials | 899 |
| Standardized attributes | 21 |
| Medical conditions investigated | 3 |
| Data integrity screening rules | 5 |
| Potential reporting issues identified | 19 |
| Unique trials flagged for review | 18 |
| Statistical visualizations | 5 |

The initial dataset includes studies discovered through searches for breast cancer, Alzheimer's disease, and type 2 diabetes.

## Data Integrity Engine

The current rule-based engine screens clinical trial records for potential reporting and accessibility concerns.

| Rule | Description |
|---|---|
| R001 | Missing reason for stopping a trial |
| R002 | Potentially uninformative stopping explanation |
| R003 | Recruiting trial without listed locations |
| R004 | Missing enrollment information |
| R005 | Missing or empty eligibility criteria |

These rules identify records for further investigation rather than establish confirmed reporting errors.

## Visualizations

### Clinical Trial Status Distribution

![Trial Status](visualizations/recruitment_status.png)

### Missing Information

![Missing Values](visualizations/missing_values.png)

### Data Integrity Findings

![Integrity Flags](visualizations/data_integrity_flags.png)

### Enrollment Distribution

![Enrollment Distribution](visualizations/enrollment_distribution.png)

### Study Type Distribution

![Study Types](visualizations/study_types.png)

## Technology Stack

- Python 3.13
- Pandas
- NumPy (supporting dependency)
- Matplotlib
- Requests
- REST APIs
- JSON and CSV
- Git and GitHub

## Project Architecture

    triallens-ai/
    ├── main.py
    ├── data_collection.py
    ├── data_processing.py
    ├── data_validation.py
    ├── visualizations.py
    ├── test_validation.py
    ├── requirements.txt
    ├── visualizations/
    ├── README.md
    └── .gitignore

## Installation

Clone the repository:

```bash
git clone https://github.com/ananyac5/triallens-ai.git
cd triallens-ai
```

Create and activate a virtual environment on macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the pipeline:

```bash
python main.py
```

Run validation tests:

```bash
python test_validation.py
```

Datasets and analytical reports are generated locally in the data directory.

## Development Roadmap

- [x] ClinicalTrials.gov API integration
- [x] Automated data collection
- [x] ETL pipeline
- [x] Exploratory data analysis
- [x] Initial data integrity engine
- [x] Statistical visualizations
- [x] Initial validation testing
- [ ] PostgreSQL database integration
- [ ] Advanced data quality and consistency detection
- [ ] NLP-based eligibility criteria analysis
- [ ] Recruitment risk modeling
- [ ] Geographic accessibility analysis
- [ ] Business intelligence dashboards
- [ ] LLM-powered clinical trial education
- [ ] Retrieval-augmented generation (RAG)
- [ ] Interactive web application
- [ ] Cloud deployment

## Data Source

ClinicalTrials.gov API v2

https://clinicaltrials.gov/data-api/api

Generated datasets are excluded from version control to avoid unnecessary redistribution of study contact information.

## Limitations

- The initial dataset is a search-based sample and is not necessarily representative of all clinical trials.
- ClinicalTrials.gov records may change over time.
- Missing information does not automatically indicate inaccurate reporting.
- Rule-based findings require further review and validation.
- The accuracy of the integrity detection engine has not yet been established.
- Machine learning and generative AI components are planned but not yet implemented.

This project is intended for research and educational purposes and does not provide medical advice or determine patient eligibility.

## Author

Sai Ananya Chintalapati

The University of Texas at Austin

Independent Healthcare Data Science and AI Project
