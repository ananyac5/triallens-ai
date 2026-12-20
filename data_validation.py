import pandas as pd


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

        # R005: Missing eligibility criteria
        if pd.isna(row["eligibility_criteria"]) or not str(row["eligibility_criteria"]).strip():
            issues.append({
                "nct_id": trial_id,
                "rule_id": "R005",
                "category": "Completeness",
                "field": "eligibility_criteria",
                "severity": "Review",
                "description": "Eligibility criteria are missing or empty."
            })

    return issues