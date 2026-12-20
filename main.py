import pandas as pd

from data_collection import collect_trials
from data_processing import (
    explore_data,
    clean_data,
    summarize_quality,
    export_data
)
from data_validation import validate_trials
from visualizations import generate_visualizations


def main():
    print("Project: TrialLens AI")

    # 1. Define research conditions
    conditions = [
        "Breast Cancer",
        "Alzheimer Disease",
        "Type 2 Diabetes"
    ]

    # 2. Collect clinical trial data
    automated_trials = []

    for condition in conditions:
        print(f"\nCollecting trials for: {condition}")

        condition_trials = collect_trials(
            condition,
            max_pages=3,
            page_size=100
        )

        automated_trials.extend(condition_trials)

    print(f"\nTotal Automated Trials: {len(automated_trials)}")

    if not automated_trials:
        print("No clinical trials collected. Exiting.")
        return

    # 3. Create DataFrame and explore data
    df = pd.DataFrame(automated_trials)
    explore_data(df)

    # 4. Clean data and summarize quality
    clean_df = clean_data(df)
    summarize_quality(df, clean_df)

    # 5. Export clinical trial datasets
    data_dir = export_data(df, clean_df)

    # 6. Run the data integrity engine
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

    # 7. Display validation results
    print("\nClinical Trial Data Integrity Report:")
    print(f"Total Trials Analyzed: {len(clean_df)}")
    print(f"Total Potential Issues: {len(issues_df)}")
    print(f"Unique Trials Flagged: {issues_df['nct_id'].nunique()}")

    print("\nIssues by Validation Rule:")
    print(issues_df["rule_id"].value_counts())

    print("\nIssues by Category:")
    print(issues_df["category"].value_counts())

    # 8. Export integrity report
    issues_df.to_csv(
        data_dir / "data_integrity_report.csv",
        index=False
    )

    # 9. Generate visualizations
    generate_visualizations(clean_df, issues_df)

    print("\nTrialLens AI Pipeline Complete!")


if __name__ == "__main__":
    main()