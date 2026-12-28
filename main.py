import json
import shutil
import pandas as pd

from datetime import datetime, timezone
from data_collection import collect_trials
from data_processing import (
    explore_data,
    clean_data,
    summarize_quality,
    export_data
)
from data_validation import validate_trials
from visualizations import generate_visualizations
from database import save_to_database, summarize_database


def main():
    print("Project: TrialLens AI")

    collected_at = datetime.now(timezone.utc)

    conditions = [
        "Breast Cancer",
        "Alzheimer Disease",
        "Type 2 Diabetes"
    ]

    max_pages = 10
    page_size = 100

    automated_trials = []

    # 1. Collect clinical trial records.
    for condition in conditions:
        print(f"\nCollecting trials for: {condition}")

        condition_trials = collect_trials(
            condition,
            max_pages=max_pages,
            page_size=page_size
        )

        if not condition_trials:
            raise RuntimeError(
                f"No trials collected for {condition}"
            )

        automated_trials.extend(condition_trials)

    print(f"\nTotal Records Collected: {len(automated_trials)}")

    # 2. Create and clean the dataset.
    df = pd.DataFrame(automated_trials)

    explore_data(df)

    clean_df = clean_data(df)

    summarize_quality(df, clean_df)

    # 3. Export datasets.
    data_dir = export_data(df, clean_df)

    # 4. Execute the integrity engine.
    validation_issues = validate_trials(clean_df)

    issues_df = pd.DataFrame(
        validation_issues,
        columns=[
            "nct_id",
            "rule_id",
            "category",
            "field",
            "severity",
            "description"
        ]
    )

    # 5. Display research findings.
    print("\nClinical Trial Data Integrity Report:")

    print(f"Total Trials Analyzed: {len(clean_df)}")
    print(f"Total Potential Issues: {len(issues_df)}")
    print(f"Unique Trials Flagged: {issues_df['nct_id'].nunique()}")

    flagged_percentage = (
        issues_df["nct_id"].nunique()
        / len(clean_df) * 100
    )

    print(f"Flagged Trial Percentage: {flagged_percentage:.2f}%")

    print("\nIssues by Validation Rule:")
    print(issues_df["rule_id"].value_counts())

    print("\nIssues by Category:")
    print(issues_df["category"].value_counts())

    # 6. Export integrity findings.
    issues_df.to_csv(
        data_dir / "data_integrity_report.csv",
        index=False
    )

    # 7. Preserve a reproducible local data snapshot.
    snapshot_id = collected_at.strftime("%Y%m%dT%H%M%S%fZ")

    snapshot_dir = data_dir / "snapshots" / snapshot_id
    snapshot_dir.mkdir(parents=True, exist_ok=False)

    for filename in [
        "collected_trials.csv",
        "cleaned_trials.csv",
        "cleaned_trials.json",
        "data_integrity_report.csv"
    ]:
        shutil.copy2(
            data_dir / filename,
            snapshot_dir / filename
        )

    metadata = {
        "collected_at": collected_at.isoformat(),
        "source": "ClinicalTrials.gov API v2",
        "search_conditions": conditions,
        "max_pages_per_condition": max_pages,
        "page_size": page_size,
        "raw_records": len(df),
        "unique_records": len(clean_df),
        "integrity_findings": len(issues_df),
        "flagged_trials": int(issues_df["nct_id"].nunique()),
        "validation_rules": 9
    }

    with open(
        snapshot_dir / "metadata.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(metadata, file, indent=4)

    print(f"\nData Snapshot Saved: {snapshot_dir}")

    # 8. Load PostgreSQL database.
    save_to_database(df, clean_df, issues_df)

    # 9. Display database statistics.
    summarize_database()

    # 10. Generate statistical visualizations.
    generate_visualizations(clean_df, issues_df)

    print("\nTrialLens AI Pipeline Complete!")


if __name__ == "__main__":
    main()