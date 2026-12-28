from pathlib import Path
import json
import pandas as pd

EVALUATION_DIR = Path("data/evaluation")
RULES = [f"R{i:03d}" for i in range(1, 10)]
LABELS = [f"{rule}_label" for rule in RULES]


def safe_divide(a, b):
    return float(a / b) if b else None


def calculate_metrics(actual, predicted, weights=None):
    actual = pd.Series(actual).reset_index(drop=True)
    predicted = pd.Series(predicted).reset_index(drop=True)

    if weights is None:
        weights = pd.Series(1, index=actual.index)
    else:
        weights = pd.Series(weights).reset_index(drop=True)

    tp = weights[(actual == 1) & (predicted == 1)].sum()
    tn = weights[(actual == 0) & (predicted == 0)].sum()
    fp = weights[(actual == 0) & (predicted == 1)].sum()
    fn = weights[(actual == 1) & (predicted == 0)].sum()

    return {
        "evaluated": len(actual),
        "true_positives": float(tp),
        "true_negatives": float(tn),
        "false_positives": float(fp),
        "false_negatives": float(fn),
        "accuracy": safe_divide(tp + tn, tp + tn + fp + fn),
        "precision": safe_divide(tp, tp + fp),
        "recall": safe_divide(tp, tp + fn),
        "f1_score": safe_divide(2 * tp, 2 * tp + fp + fn),
        "specificity": safe_divide(tn, tn + fp)
    }


def main():
    annotations = pd.read_csv(
        EVALUATION_DIR / "manual_annotations.csv"
    )

    predictions = pd.read_csv(
        EVALUATION_DIR / "predictions.csv"
    )

    rule_predictions = pd.read_csv(
        EVALUATION_DIR / "rule_predictions.csv"
    )

    sample = pd.read_csv(
        EVALUATION_DIR / "annotation_sample.csv"
    )

    with open(EVALUATION_DIR / "sampling_metadata.json") as f:
        metadata = json.load(f)

    assert annotations["nct_id"].is_unique
    assert predictions["nct_id"].is_unique
    assert sample["nct_id"].is_unique
    assert len(annotations) == 100
    assert set(annotations["nct_id"]) == set(predictions["nct_id"])
    assert set(annotations["nct_id"]) == set(sample["nct_id"])
    assert annotations["nct_id"].equals(sample["nct_id"])

    allowed = {
        "ISSUE", "NO_ISSUE",
        "UNCERTAIN", "NOT_APPLICABLE"
    }

    assert annotations[LABELS].isin(allowed).all().all()

    evidence_columns = [
        c for c in sample.columns
        if c not in LABELS + ["review_notes"]
    ]

    pd.testing.assert_frame_equal(
        annotations[evidence_columns].reset_index(drop=True),
        sample[evidence_columns].reset_index(drop=True),
        check_dtype=False
    )

    assert predictions["predicted_flag"].isin([0, 1]).all()
    assert rule_predictions["rule_id"].isin(RULES).all()
    assert set(rule_predictions["nct_id"]).issubset(
        set(predictions["nct_id"])
    )

    flagged_ids = set(
        predictions.loc[
            predictions["predicted_flag"] == 1, "nct_id"
        ]
    )

    assert flagged_ids == set(rule_predictions["nct_id"])

    formal = annotations[
        annotations["review_phase"] == "FORMAL"
    ].copy()

    assert len(formal) == 95

    formal = formal.merge(
        predictions,
        on="nct_id",
        validate="one_to_one"
    )

    prediction_pairs = set(
        zip(
            rule_predictions["nct_id"],
            rule_predictions["rule_id"]
        )
    )

    rule_rows = []

    for _, row in formal.iterrows():
        for rule in RULES:
            rule_rows.append({
                "nct_id": row["nct_id"],
                "rule_id": rule,
                "manual_label": row[f"{rule}_label"],
                "predicted": int(
                    (row["nct_id"], rule) in prediction_pairs
                )
            })

    assessments = pd.DataFrame(rule_rows)

    eligible = assessments[
        assessments["manual_label"].isin(
            ["ISSUE", "NO_ISSUE"]
        )
    ].copy()

    eligible["actual"] = (
        eligible["manual_label"] == "ISSUE"
    ).astype(int)

    overall_rule_metrics = calculate_metrics(
        eligible["actual"],
        eligible["predicted"]
    )

    per_rule = []

    for rule in RULES:
        all_rows = assessments[
            assessments["rule_id"] == rule
        ]

        rows = eligible[
            eligible["rule_id"] == rule
        ]

        metrics = calculate_metrics(
            rows["actual"],
            rows["predicted"]
        )

        metrics["rule_id"] = rule
        metrics["total_assessments"] = len(all_rows)
        metrics["uncertain"] = int(
            (all_rows["manual_label"] == "UNCERTAIN").sum()
        )
        metrics["not_applicable"] = int(
            (all_rows["manual_label"] == "NOT_APPLICABLE").sum()
        )
        metrics["coverage"] = safe_divide(
            len(rows), len(all_rows)
        )

        per_rule.append(metrics)

    # Trial-level reference:
    # Positive if at least one issue is identified.
    # Negative if at least one rule is assessable,
    # no issues are identified, and none are uncertain.
    # Otherwise exclude from the primary trial-level metrics.

    has_issue = formal[LABELS].eq("ISSUE").any(axis=1)
    has_uncertain = formal[LABELS].eq("UNCERTAIN").any(axis=1)
    has_assessable = formal[LABELS].isin(
        ["ISSUE", "NO_ISSUE"]
    ).any(axis=1)

    formal["actual"] = has_issue.astype(int)

    trial_evaluation = formal[
        has_issue | (~has_uncertain & has_assessable)
    ].copy()

    trial_metrics = calculate_metrics(
        trial_evaluation["actual"],
        trial_evaluation["predicted_flag"]
    )

    # Recalculate weights after excluding pilot records.
    population = {
        1: metadata["flagged_population"],
        0: metadata["unflagged_population"]
    }

    counts = formal["predicted_flag"].value_counts()

    assert all(counts.get(k, 0) > 0 for k in population)

    trial_evaluation["adjusted_weight"] = (
        trial_evaluation["predicted_flag"].map({
            k: population[k] / counts[k]
            for k in population
        })
    )

    weighted_metrics = calculate_metrics(
        trial_evaluation["actual"],
        trial_evaluation["predicted_flag"],
        trial_evaluation["adjusted_weight"]
    )

    disagreements = eligible[
        eligible["actual"] != eligible["predicted"]
    ].copy()

    excluded_flags = assessments[
        ~assessments["manual_label"].isin(
            ["ISSUE", "NO_ISSUE"]
        ) & (assessments["predicted"] == 1)
    ].copy()

    summary = {
        "snapshot": metadata["snapshot"],
        "total_records": len(annotations),
        "formal_records": len(formal),
        "pilot_records": len(annotations) - len(formal),
        "total_formal_assessments": len(assessments),
        "assessable_rule_labels": len(eligible),
        "rule_coverage": safe_divide(
            len(eligible), len(assessments)
        ),
        "trial_coverage": safe_divide(
            len(trial_evaluation), len(formal)
        ),
        "formal_label_counts": {
            k: int(v)
            for k, v in assessments[
                "manual_label"
            ].value_counts().items()
        },
        "rule_level_metrics": overall_rule_metrics,
        "trial_level_metrics": trial_metrics,
        "exploratory_weighted_trial_metrics": weighted_metrics,
        "rule_disagreements": len(disagreements),
        "excluded_predicted_flags": len(excluded_flags),
        "limitations": [
            "AI-assisted reference annotations",
            "No independent expert validation",
            "Flag-enriched evaluation sample",
            "Uncertain and non-applicable rule labels excluded",
            "Weighted estimates conditional on assessable records",
            "No population-wide performance guarantee"
        ]
    }

    pd.DataFrame(per_rule).to_csv(
        EVALUATION_DIR / "per_rule_metrics.csv",
        index=False
    )

    disagreements.to_csv(
        EVALUATION_DIR / "evaluation_disagreements.csv",
        index=False
    )

    excluded_flags.to_csv(
        EVALUATION_DIR / "excluded_predicted_flags.csv",
        index=False
    )

    with open(
        EVALUATION_DIR / "evaluation_summary.json", "w"
    ) as f:
        json.dump(summary, f, indent=4)

    print("\nTRIALLENS AI - EVALUATION RESULTS")
    print("=" * 50)
    print(json.dumps(summary, indent=4))

    print("\nPER-RULE PERFORMANCE")
    print(pd.DataFrame(per_rule).to_string(index=False))

    print("\nEvaluation results saved successfully!")


if __name__ == "__main__":
    main()