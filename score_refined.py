
from pathlib import Path
import json
import pandas as pd

from data_validation import validate_trials
from score_evaluation import calculate_metrics


BASELINE_DIR = Path("data/evaluation_baseline_v1")
OUTPUT_DIR = Path("data/evaluation_refined_v2")

RULES = [f"R{i:03d}" for i in range(1, 10)]


def main():
    annotations = pd.read_csv(
        BASELINE_DIR / "manual_annotations.csv"
    )

    with open(BASELINE_DIR / "evaluation_summary.json") as f:
        baseline = json.load(f)

    formal = annotations[
        annotations["review_phase"] == "FORMAL"
    ].copy()

    assert len(formal) == 95
    assert formal["nct_id"].is_unique

    findings = pd.DataFrame(validate_trials(formal))

    prediction_pairs = set(zip(
        findings["nct_id"],
        findings["rule_id"]
    ))

    rows = []

    for _, row in formal.iterrows():
        for rule in RULES:
            label = row[f"{rule}_label"]

            rows.append({
                "nct_id": row["nct_id"],
                "rule_id": rule,
                "manual_label": label,
                "predicted": int(
                    (row["nct_id"], rule) in prediction_pairs
                )
            })

    assessments = pd.DataFrame(rows)

    eligible = assessments[
        assessments["manual_label"].isin(
            ["ISSUE", "NO_ISSUE"]
        )
    ].copy()

    eligible["actual"] = (
        eligible["manual_label"] == "ISSUE"
    ).astype(int)

    assert len(eligible) == baseline["assessable_rule_labels"]

    refined = calculate_metrics(
        eligible["actual"],
        eligible["predicted"]
    )

    disagreements = eligible[
        eligible["actual"] != eligible["predicted"]
    ]

    excluded_flags = assessments[
        ~assessments["manual_label"].isin(
            ["ISSUE", "NO_ISSUE"]
        ) & (assessments["predicted"] == 1)
    ]

    per_rule = []

    for rule in RULES:
        subset = eligible[
            eligible["rule_id"] == rule
        ]

        metrics = calculate_metrics(
            subset["actual"],
            subset["predicted"]
        )

        metrics["rule_id"] = rule
        per_rule.append(metrics)

    original = baseline["rule_level_metrics"]

    comparison = []

    for metric in [
        "accuracy",
        "precision",
        "recall",
        "f1_score",
        "specificity",
        "false_positives",
        "false_negatives"
    ]:
        comparison.append({
            "metric": metric,
            "baseline": original[metric],
            "refined": refined[metric],
            "change": refined[metric] - original[metric]
        })

    summary = {
        "evaluation_type": "Post-evaluation refinement",
        "snapshot": baseline["snapshot"],
        "formal_records": len(formal),
        "total_assessments": len(assessments),
        "assessable_labels": len(eligible),
        "rule_coverage": len(eligible) / len(assessments),
        "baseline_metrics": original,
        "refined_metrics": refined,
        "remaining_disagreements": len(disagreements),
        "excluded_predicted_flags": len(excluded_flags),
        "improvement": (
            "R005 enhanced with normalized exact-match "
            "placeholder detection."
        ),
        "limitations": [
            "Same evaluation sample reused after refinement",
            "Not independent validation",
            "AI-assisted reference annotations",
            "No independent expert validation",
            "Flag-enriched sample",
            "Uncertain and non-applicable assessments excluded",
            "No population-wide performance guarantee"
        ]
    }

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    findings.to_csv(
        OUTPUT_DIR / "refined_findings.csv",
        index=False
    )

    disagreements.to_csv(
        OUTPUT_DIR / "remaining_disagreements.csv",
        index=False
    )

    excluded_flags.to_csv(
        OUTPUT_DIR / "excluded_predicted_flags.csv",
        index=False
    )

    pd.DataFrame(per_rule).to_csv(
        OUTPUT_DIR / "per_rule_metrics.csv",
        index=False
    )

    pd.DataFrame(comparison).to_csv(
        OUTPUT_DIR / "baseline_comparison.csv",
        index=False
    )

    with open(OUTPUT_DIR / "refined_summary.json", "w") as f:
        json.dump(summary, f, indent=4)

    print("\nTRIALLENS AI - REFINED EVALUATION")
    print("=" * 50)

    print(pd.DataFrame(comparison).to_string(index=False))

    print("\nRemaining disagreements:", len(disagreements))
    print("Excluded predicted flags:", len(excluded_flags))
    print("Results saved to:", OUTPUT_DIR)
    print("Original baseline preserved.")


if __name__ == "__main__":
    main()
