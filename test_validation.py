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

def test_age_validation():
    age_cases = [
        ("AGE001", "18 Years", "65 Years"),
        ("AGE002", "65 Years", "40 Years"),
        ("AGE003", "6 Months", "2 Years"),
        ("AGE004", "2 Years", "6 Months"),
        ("AGE005", "18 Years", "18 Years"),
        ("AGE006", "18 Years", None)
    ]

    test_data = pd.DataFrame([
        {
            "nct_id": trial_id,
            "status": "COMPLETED",
            "why_stopped": None,
            "location_count": 1,
            "enrollment": 100,
            "eligibility_criteria": "Age-based eligibility",
            "minimum_age": minimum,
            "maximum_age": maximum
        }
        for trial_id, minimum, maximum in age_cases
    ])

    issues = validate_trials(test_data)

    detected_rules = {
        (issue["nct_id"], issue["rule_id"])
        for issue in issues
    }

    expected_rules = {
        ("AGE002", "R006"),
        ("AGE004", "R006")
    }

    assert detected_rules == expected_rules
    assert len(issues) == 2

    print("All six age validation test cases passed!")

def test_date_validation():
    date_cases = [
        ("DATE001", "2023-01-15", "2025-06-20"),
        ("DATE002", "2025-01-15", "2023-06-20"),
        ("DATE003", "2024-05-10", "2024-05-10"),
        ("DATE004", "2024-06", "2024-01"),
        ("DATE005", "2024-05", "2024-05-18"),
        ("DATE006", "2024-01-15", None),
        ("DATE007", "invalid", "2024-06-20"),
        ("DATE008", "2025", "2024")
    ]

    test_data = pd.DataFrame([
        {
            "nct_id": trial_id,
            "status": "COMPLETED",
            "why_stopped": None,
            "location_count": 1,
            "enrollment": 100,
            "eligibility_criteria": "Adults",
            "start_date": start,
            "completion_date": completion
        }
        for trial_id, start, completion in date_cases
    ])

    issues = validate_trials(test_data)

    detected_rules = {
        (issue["nct_id"], issue["rule_id"])
        for issue in issues
    }

    expected_rules = {
        ("DATE002", "R007"),
        ("DATE004", "R007"),
        ("DATE008", "R007")
    }

    assert detected_rules == expected_rules
    assert len(issues) == 3

    print("All eight date validation test cases passed!")   

def test_enrollment_validation():
    enrollment_cases = [
        ("ENR001", "COMPLETED", 100, "ACTUAL"),
        ("ENR002", "COMPLETED", -10, "ACTUAL"),
        ("ENR003", "WITHDRAWN", 0, "ACTUAL"),
        ("ENR004", "WITHDRAWN", 50, "ACTUAL"),
        ("ENR005", "WITHDRAWN", 50, "ESTIMATED"),
        ("ENR006", "COMPLETED", None, "ACTUAL"),
        ("ENR007", "WITHDRAWN", 50, None),
        ("ENR008", "RECRUITING", 100, "ESTIMATED")
    ]

    test_data = pd.DataFrame([
        {
            "nct_id": trial_id,
            "status": status,
            "why_stopped": "Funding discontinued",
            "location_count": 1,
            "enrollment": enrollment,
            "enrollment_type": enrollment_type,
            "eligibility_criteria": "Adults"
        }
        for trial_id, status, enrollment, enrollment_type
        in enrollment_cases
    ])

    issues = validate_trials(test_data)

    detected_rules = {
        (issue["nct_id"], issue["rule_id"])
        for issue in issues
    }

    expected_rules = {
        ("ENR002", "R008"),
        ("ENR004", "R009"),
        ("ENR006", "R004")
    }

    assert detected_rules == expected_rules
    assert len(issues) == 3

    print("All eight enrollment validation test cases passed!")

if __name__ == "__main__":
    test_validation_rules()
    test_age_validation()
    test_date_validation()
    test_enrollment_validation()