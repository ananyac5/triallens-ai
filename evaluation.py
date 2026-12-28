import json
from pathlib import Path

import pandas as pd


DATA_DIR = Path("data")
EVALUATION_DIR = DATA_DIR / "evaluation"
RANDOM_SEED = 42
SAMPLE_SIZE = 100


def generate_annotation_sample():
    snapshots = sorted(
        (DATA_DIR / "snapshots").iterdir()
    )

    if not snapshots:
        raise FileNotFoundError("No data snapshots found.")

    snapshot = snapshots[-1]

    trials = pd.read_json(
        snapshot / "cleaned_trials.json"
    )

    findings = pd.read_csv(
        snapshot / "data_integrity_report.csv"
    )

    flagged_ids = set(findings["nct_id"])

    flagged = trials[
        trials["nct_id"].isin(flagged_ids)
    ].copy()

    unflagged = trials[
        ~trials["nct_id"].isin(flagged_ids)
    ].copy()

    flagged_count = min(len(flagged), 60)

    unflagged_count = min(
        SAMPLE_SIZE - flagged_count,
        len(unflagged)
    )

    flagged_sample = flagged.sample(
        n=flagged_count,
        random_state=RANDOM_SEED
    )

    unflagged_sample = unflagged.sample(
        n=unflagged_count,
        random_state=RANDOM_SEED
    )

    sample = pd.concat(
        [flagged_sample, unflagged_sample],
        ignore_index=True
    )

    sample = sample.sample(
        frac=1,
        random_state=RANDOM_SEED
    ).reset_index(drop=True)

    EVALUATION_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    columns = [
        "nct_id",
        "title",
        "status",
        "why_stopped",
        "study_type",
        "start_date",
        "completion_date",
        "start_date_type",
        "completion_date_type",
        "minimum_age",
        "maximum_age",
        "enrollment",
        "enrollment_type",
        "location_count",
        "eligibility_criteria"
    ]

    annotations = sample[columns].copy()

    annotations["registry_url"] = (
        "https://clinicaltrials.gov/study/"
        + annotations["nct_id"]
    )

    for number in range(1, 10):
        annotations[f"R{number:03d}_label"] = ""

    annotations["review_notes"] = ""

    annotations.to_csv(
        EVALUATION_DIR / "annotation_sample.csv",
        index=False
    )

    # Keep automated predictions separate
    # to reduce annotation bias.

    predictions = sample[["nct_id"]].copy()

    predictions["predicted_flag"] = (
        predictions["nct_id"]
        .isin(flagged_ids)
        .astype(int)
    )

    predictions["sampling_weight"] = (
        predictions["predicted_flag"].map({
            1: len(flagged) / max(flagged_count, 1),
            0: len(unflagged) / max(unflagged_count, 1)
        })
    )

    predictions.to_csv(
        EVALUATION_DIR / "predictions.csv",
        index=False
    )

    sampled_findings = findings[
        findings["nct_id"].isin(sample["nct_id"])
    ]

    sampled_findings.to_csv(
        EVALUATION_DIR / "rule_predictions.csv",
        index=False
    )

    metadata = {
        "snapshot": snapshot.name,
        "random_seed": RANDOM_SEED,
        "population_size": len(trials),
        "flagged_population": len(flagged),
        "unflagged_population": len(unflagged),
        "flagged_sample": flagged_count,
        "unflagged_sample": unflagged_count,
        "sample_size": len(sample)
    }

    with open(
        EVALUATION_DIR / "sampling_metadata.json",
        "w"
    ) as file:
        json.dump(metadata, file, indent=4)

    print("\nAnnotation Sample Generated!")
    print(f"Source snapshot: {snapshot.name}")
    print(f"Total sampled trials: {len(sample)}")
    print(f"Flagged trials sampled: {flagged_count}")
    print(f"Unflagged trials sampled: {unflagged_count}")
    print(f"Output directory: {EVALUATION_DIR}")


if __name__ == "__main__":
    generate_annotation_sample()