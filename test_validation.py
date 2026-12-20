import pandas as pd
from data_validation import validate_trials


def test_validation_rules():
    # Create synthetic clinical trial records
    test_data = pd.DataFrame([
        {
            "nct_id": "TEST001",
            "status": "TERMINATED",
            "why_stopped": None,
            "location_count": 1,
            "enrollment": 100,
            "eligibility_criteria": "Adults aged 18 and above"
        },
        {
            "nct_id": "TEST002",
            "status": "WITHDRAWN",
            "why_stopped": "test",
            "location_count": 1,
            "enrollment": 0,
            "eligibility_criteria": "Adults aged 18 and above"
        },
        {
            "nct_id": "TEST003",
            "status": "RECRUITING",
            "why_stopped": None,
            "location_count": 0,
            "enrollment": None,
            "eligibility_criteria": ""
        }
    ])

    issues = validate_trials(test_data)

    detected_rules = {
        (issue["nct_id"], issue["rule_id"])
        for issue in issues
    }

    expected_rules = {
        ("TEST001", "R001"),
        ("TEST002", "R002"),
        ("TEST003", "R003"),
        ("TEST003", "R004"),
        ("TEST003", "R005")
    }

    assert detected_rules == expected_rules
    assert len(issues) == 5

    print("All five validation rule tests passed!")


if __name__ == "__main__":
    test_validation_rules()