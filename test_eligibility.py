
import pandas as pd
import pytest

from data_validation import validate_trials


@pytest.mark.parametrize(
    "eligibility, expected_flag",
    [
        (None, True),
        (float("nan"), True),
        ("", True),
        ("   ", True),
        ("No eligibility criteria", True),
        ("NO ELIGIBILITY CRITERIA", True),
        ("No eligibility criteria.", True),
        ("  No eligibility criteria  ", True),
        ("Not provided", True),
        ("Not available", True),
        ("Not reported", True),
        ("N/A", True),
        ("None", True),
        ("Adults aged 18-65 years", False),
        ("No exclusion criteria", False),
        ("Patients diagnosed with breast cancer", False),
        (
            "Inclusion criteria: Adults aged 18 years or older.",
            False
        ),
        (
            "Inclusion criteria: Adults. Exclusion criteria: None.",
            False
        ),
    ]
)
def test_eligibility_validation(eligibility, expected_flag):

    trial = pd.DataFrame([{
        "nct_id": "NCT_TEST",
        "status": "COMPLETED",
        "why_stopped": None,
        "location_count": 1,
        "enrollment": 100,
        "enrollment_type": "ACTUAL",
        "eligibility_criteria": eligibility,
        "minimum_age": "18 Years",
        "maximum_age": "65 Years",
        "start_date": "2020-01-01",
        "completion_date": "2022-01-01"
    }])

    findings = validate_trials(trial)

    detected = any(
        finding["rule_id"] == "R005"
        for finding in findings
    )

    assert detected == expected_flag
