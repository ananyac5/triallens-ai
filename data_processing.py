import pandas as pd
from pathlib import Path


def explore_data(df):
    print("\nDataset Preview:")
    print(df.head())

    print(f"\nDataset Shape: {df.shape}")

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nDataset Information:")
    df.info()

    print("\nMissing Values per Column:")
    print(df.isnull().sum())

    print("\nDuplicate Trial IDs:")
    print(df.duplicated(subset=["nct_id"]).sum())

    print("\nRecruitment Status Distribution:")
    print(df["status"].value_counts())

    print("\nEnrollment Statistics:")
    print(df["enrollment"].describe())


def clean_data(df):
    clean_df = df.copy()

    clean_df = clean_df.drop_duplicates(subset=["nct_id"])
    clean_df = clean_df.reset_index(drop=True)

    return clean_df


def summarize_quality(df, clean_df):
    print("\nData Quality Summary:")
    print(f"Original Records: {len(df)}")
    print(f"Records After Deduplication: {len(clean_df)}")

    print(
        f"Trials Without Listed Locations: "
        f"{(clean_df['location_count'] == 0).sum()}"
    )

    print(
        f"Trials With Missing Enrollment: "
        f"{clean_df['enrollment'].isna().sum()}"
    )

    print(
        f"Trials With Zero Enrollment: "
        f"{(clean_df['enrollment'] == 0).sum()}"
    )


def export_data(df, clean_df):
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)

    df.to_csv(
        data_dir / "collected_trials.csv",
        index=False
    )

    clean_df.to_csv(
        data_dir / "cleaned_trials.csv",
        index=False
    )

    clean_df.to_json(
        data_dir / "cleaned_trials.json",
        orient="records",
        indent=4
    )

    print("\nData Export Complete!")
    print(f"Original Records Saved: {len(df)}")
    print(f"Unique Records Saved: {len(clean_df)}")

    return data_dir