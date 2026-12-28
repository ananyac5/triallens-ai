import pandas as pd
from nlp_analysis import (
    extract_age_requirements,
    analyze_eligibility
)


def test_age_range():
    text = "Inclusion Criteria: Participants aged 18 to 65 years."

    assert extract_age_requirements(text) == [
        ("maximum", 65),
        ("minimum", 18)
    ]


def test_minimum_age():
    text = "Inclusion Criteria: Adults aged 18 years or older."

    assert extract_age_requirements(text) == [
        ("minimum", 18)
    ]


def test_disease_duration():
    text = (
        "Inclusion Criteria: Diagnosed with diabetes "
        "at least 5 years ago."
    )

    assert extract_age_requirements(text) == []


def test_exclusion_context():
    text = (
        "Inclusion Criteria: Adults. "
        "Exclusion Criteria: Age >= 65."
    )

    assert extract_age_requirements(text) == []


def test_missing_text():
    assert extract_age_requirements(None) == []


def test_age_discrepancy():
    trials = pd.DataFrame([
        {
            "nct_id": "TEST_NLP001",
            "minimum_age": "18 Years",
            "maximum_age": "65 Years",
            "eligibility_criteria":
                "Inclusion Criteria: Participants aged 21 to 65 years."
        }
    ])

    findings = analyze_eligibility(trials)

    assert len(findings) == 1
    assert findings.iloc[0]["structured_age"] == 18
    assert findings.iloc[0]["extracted_age"] == 21
