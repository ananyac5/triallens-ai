
import pandas as pd
import re
from datetime import date
import calendar


def age_to_days(age):
    if pd.isna(age):
        return None

    match = re.fullmatch(
        r"(\d+)\s+(Minutes?|Hours?|Days?|Weeks?|Months?|Years?)",
        str(age).strip(),
        re.IGNORECASE
    )

    if not match:
        return None

    value = int(match.group(1))
    unit = match.group(2).lower().rstrip("s")

    conversion_factors = {
        "minute": 1 / 1440,
        "hour": 1 / 24,
        "day": 1,
        "week": 7,
        "month": 30.4375,
        "year": 365.25
    }

    return value * conversion_factors[unit]


def parse_date_range(value):
    if pd.isna(value):
        return None

    value = str(value).strip()

    try:
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
            parsed = date.fromisoformat(value)
            return parsed, parsed

        elif re.fullmatch(r"\d{4}-\d{2}", value):
            year, month = map(int, value.split("-"))
            last_day = calendar.monthrange(year, month)[1]

            return (
                date(year, month, 1),
                date(year, month, last_day)
            )

        elif re.fullmatch(r"\d{4}", value):
            year = int(value)

            return (
                date(year, 1, 1),
                date(year, 12, 31)
            )

    except ValueError:
        return None

    return None


def validate_trials(df):
    issues = []

    for index, row in df.iterrows():
        trial_id = row["nct_id"]
        status = row["status"]
        reason = row["why_stopped"]

        # R001: Missing reason for stopping
        if status in ["TERMINATED", "WITHDRAWN", "SUSPENDED"]:
            if pd.isna(reason) or not str(reason).strip():
                issues.append({
                    "nct_id": trial_id,
                    "rule_id": "R001",
                    "category": "Completeness",
                    "field": "why_stopped",
                    "severity": "Review",
                    "description": "Stopped or suspended trial has no reported reason."
                })

            # R002: Potentially uninformative stopping reason
            elif str(reason).strip().lower() in ["test", "unknown", "n/a", "none"]:
                issues.append({
                    "nct_id": trial_id,
                    "rule_id": "R002",
                    "category": "Clarity",
                    "field": "why_stopped",
                    "severity": "Review",
                    "description": "Stopping reason may be uninformative."
                })

        # R003: Recruiting trial without listed locations
        if status == "RECRUITING" and row["location_count"] == 0:
            issues.append({
                "nct_id": trial_id,
                "rule_id": "R003",
                "category": "Accessibility",
                "field": "locations",
                "severity": "Review",
                "description": "Recruiting trial has no listed study locations."
            })

        # R004: Missing enrollment information
        if pd.isna(row["enrollment"]):
            issues.append({
                "nct_id": trial_id,
                "rule_id": "R004",
                "category": "Completeness",
                "field": "enrollment",
                "severity": "Review",
                "description": "Enrollment information is missing."
            })

        # R005: Missing or placeholder eligibility criteria
        eligibility = row["eligibility_criteria"]

        eligibility_text = (
            "" if pd.isna(eligibility)
            else str(eligibility).strip().casefold().rstrip(".").strip()
        )

        eligibility_placeholders = {
            "",
            "no eligibility criteria",
            "not provided",
            "not available",
            "not reported",
            "n/a",
            "none"
        }

        if eligibility_text in eligibility_placeholders:
            issues.append({
                "nct_id": trial_id,
                "rule_id": "R005",
                "category": "Completeness",
                "field": "eligibility_criteria",
                "severity": "Review",
                "description": "Eligibility criteria are missing, empty, or contain placeholder text."
            })

        # R006: Inconsistent minimum and maximum ages
        minimum_age = age_to_days(row.get("minimum_age"))
        maximum_age = age_to_days(row.get("maximum_age"))

        if minimum_age is not None and maximum_age is not None:
            if minimum_age > maximum_age:
                issues.append({
                    "nct_id": trial_id,
                    "rule_id": "R006",
                    "category": "Consistency",
                    "field": "minimum_age, maximum_age",
                    "severity": "Review",
                    "description": "Minimum eligible age exceeds maximum eligible age."
                })

        # R007: Completion date precedes start date
        start_range = parse_date_range(row.get("start_date"))
        completion_range = parse_date_range(row.get("completion_date"))

        if start_range is not None and completion_range is not None:
            earliest_start = start_range[0]
            latest_completion = completion_range[1]

            if latest_completion < earliest_start:
                issues.append({
                    "nct_id": trial_id,
                    "rule_id": "R007",
                    "category": "Consistency",
                    "field": "start_date, completion_date",
                    "severity": "Review",
                    "description": "Latest possible completion date precedes earliest possible start date."
                })

        # R008: Negative enrollment count
        enrollment = pd.to_numeric(
            row.get("enrollment"),
            errors="coerce"
        )

        if pd.notna(enrollment) and enrollment < 0:
            issues.append({
                "nct_id": trial_id,
                "rule_id": "R008",
                "category": "Validity",
                "field": "enrollment",
                "severity": "Review",
                "description": "Reported enrollment count is negative."
            })

        # R009: Withdrawn trial with nonzero actual enrollment
        enrollment_type = str(
            row.get("enrollment_type", "")
        ).strip().upper()

        if (
            status == "WITHDRAWN"
            and enrollment_type == "ACTUAL"
            and pd.notna(enrollment)
            and enrollment > 0
        ):
            issues.append({
                "nct_id": trial_id,
                "rule_id": "R009",
                "category": "Consistency",
                "field": "status, enrollment, enrollment_type",
                "severity": "Review",
                "description": "Withdrawn trial reports positive actual enrollment."
            })

    return issues
