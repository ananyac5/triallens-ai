import matplotlib.pyplot as plt
from pathlib import Path


def generate_visualizations(df, issues_df):
    output_dir = Path("visualizations")
    output_dir.mkdir(exist_ok=True)

    # Chart 1: Recruitment status distribution
    status_counts = df["status"].value_counts()

    plt.figure(figsize=(12, 6))

    status_counts.plot(kind="bar", color="steelblue")

    plt.title("Clinical Trial Recruitment Status Distribution")
    plt.xlabel("Trial Status")
    plt.ylabel("Number of Trials")
    plt.xticks(rotation=45, ha="right")

    plt.tight_layout()

    plt.savefig(
        output_dir / "recruitment_status.png",
        dpi=300
    )

        # Chart 2: Missing data analysis
    missing_counts = df.isna().sum()
    missing_counts = missing_counts[missing_counts > 0]
    missing_counts = missing_counts.sort_values()

    plt.figure(figsize=(10, 6))

    missing_counts.plot(kind="barh", color="darkorange")

    plt.title("Missing Information Across Clinical Trial Records")
    plt.xlabel("Number of Missing Values")
    plt.ylabel("Clinical Trial Attribute")
    plt.tight_layout()

    plt.savefig(output_dir / "missing_values.png", dpi=300)
    plt.close()

    # Chart 3: Data integrity findings
    rule_counts = issues_df["rule_id"].value_counts()
    rule_counts = rule_counts.reindex(
        ["R001", "R002", "R003", "R004", "R005"],
        fill_value=0
    )

    plt.figure(figsize=(10, 6))

    rule_counts.plot(kind="bar", color="indianred")

    plt.title("Potential Data Integrity Issues by Validation Rule")
    plt.xlabel("Validation Rule")
    plt.ylabel("Number of Flags")
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(output_dir / "data_integrity_flags.png", dpi=300)
    plt.close()

    # Chart 4: Enrollment distribution
    enrollment = df["enrollment"].dropna()
    positive_enrollment = enrollment[enrollment > 0]

    plt.figure(figsize=(10, 6))

    plt.hist(
        positive_enrollment,
        bins=30,
        color="teal",
        edgecolor="white",
        log=True
    )

    plt.title("Positive Clinical Trial Enrollment Distribution")
    plt.xlabel("Reported Enrollment")
    plt.ylabel("Frequency (Log Scale)")
    plt.tight_layout()

    plt.savefig(output_dir / "enrollment_distribution.png", dpi=300)
    plt.close()

    # Chart 5: Study type distribution
    study_counts = df["study_type"].value_counts()

    plt.figure(figsize=(9, 6))

    study_counts.plot(kind="bar", color="mediumpurple")

    plt.title("Clinical Trial Study Type Distribution")
    plt.xlabel("Study Type")
    plt.ylabel("Number of Trials")
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(output_dir / "study_types.png", dpi=300)
    plt.close()

    print("\nAll five visualizations generated successfully!")

    plt.close()