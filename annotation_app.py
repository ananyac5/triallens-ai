from pathlib import Path

import pandas as pd
import streamlit as st


DATA_DIR = Path("data/evaluation")
SAMPLE_FILE = DATA_DIR / "annotation_sample.csv"
OUTPUT_FILE = DATA_DIR / "manual_annotations.csv"

PILOT_COUNT = 5

st.set_page_config(
    page_title="TrialLens AI | Research Review",
    page_icon="🔬",
    layout="wide"
)

LABELS = [
    "UNREVIEWED",
    "ISSUE",
    "NO_ISSUE",
    "UNCERTAIN",
    "NOT_APPLICABLE"
]

RULES = {
    "R001": (
        "Missing stopping reason",
        "Flag stopped or suspended trials with no stopping reason.",
        ["status", "why_stopped"]
    ),
    "R002": (
        "Uninformative stopping reason",
        "Flag clearly uninformative reasons. If absent or irrelevant, select NOT_APPLICABLE.",
        ["status", "why_stopped"]
    ),
    "R003": (
        "Missing recruiting locations",
        "Flag recruiting trials with zero listed locations.",
        ["status", "location_count"]
    ),
    "R004": (
        "Missing enrollment",
        "Flag absent enrollment. Zero is a valid value.",
        ["enrollment"]
    ),
    "R005": (
        "Missing eligibility criteria",
        "Flag missing or empty eligibility text.",
        ["eligibility_criteria"]
    ),
    "R006": (
        "Inconsistent age requirements",
        "Flag clearly reversed age limits. Consider units. If comparison is impossible, select UNCERTAIN.",
        ["minimum_age", "maximum_age"]
    ),
    "R007": (
        "Inconsistent trial dates",
        "Flag completion dates definitely before start dates. Consider partial dates.",
        ["start_date", "completion_date",
         "start_date_type", "completion_date_type"]
    ),
    "R008": (
        "Negative enrollment",
        "Flag negative participant counts. Missing counts cannot be assessed.",
        ["enrollment"]
    ),
    "R009": (
        "Withdrawn trial enrollment",
        "Flag withdrawn trials with positive ACTUAL enrollment. Estimated enrollment is not applicable.",
        ["status", "enrollment", "enrollment_type"]
    )
}

LABEL_COLUMNS = [
    f"{rule}_label" for rule in RULES
]


if not SAMPLE_FILE.exists():
    st.error("Run evaluation.py first.")
    st.stop()


sample = pd.read_csv(
    SAMPLE_FILE,
    keep_default_na=False,
    dtype=str
)

if OUTPUT_FILE.exists():
    df = pd.read_csv(
        OUTPUT_FILE,
        keep_default_na=False,
        dtype=str
    )

    if df["nct_id"].tolist() != sample["nct_id"].tolist():
        st.error("Saved annotations do not match the current sample.")
        st.stop()

else:
    df = sample.copy()


for column in LABEL_COLUMNS:
    df[column] = df[column].replace(
        "", "UNREVIEWED"
    )

df["review_phase"] = [
    "PILOT" if i < PILOT_COUNT else "FORMAL"
    for i in range(len(df))
]

completed = df[LABEL_COLUMNS].isin(
    LABELS[1:]
).all(axis=1)

completed_count = int(completed.sum())

formal_mask = df["review_phase"] == "FORMAL"

formal_completed = int(
    (completed & formal_mask).sum()
)

if "record_index" not in st.session_state:
    remaining = df.index[~completed].tolist()

    st.session_state.record_index = (
        remaining[0] + 1 if remaining else 1
    )


st.sidebar.title("Research Workspace")

st.sidebar.progress(completed_count / len(df))

st.sidebar.metric(
    "Total reviewed",
    f"{completed_count}/{len(df)}"
)

st.sidebar.metric(
    "Formal evaluation",
    f"{formal_completed}/{len(df) - PILOT_COUNT}"
)

selected = st.sidebar.number_input(
    "Select record",
    min_value=1,
    max_value=len(df),
    key="record_index"
)

index = int(selected) - 1
record = df.iloc[index]


st.title("TrialLens AI")
st.caption("Clinical Trial Data Integrity — Research Review")

if record["review_phase"] == "PILOT":
    st.info(
        "Practice record — excluded from formal evaluation."
    )

st.subheader(f"Record {index + 1} of {len(df)}")

st.write(f"**NCT ID:** {record['nct_id']}")
st.write(f"**Title:** {record['title'] or 'Not reported'}")

st.link_button(
    "View Registry Record",
    record["registry_url"]
)

c1, c2, c3 = st.columns(3)

c1.metric("Status", record["status"])
c2.metric("Enrollment", record["enrollment"] or "Missing")
c3.metric("Locations", record["location_count"])

st.divider()


def save_annotation(advance=False):
    for rule in RULES:
        column = f"{rule}_label"
        key = f"{rule}_{index}"

        df.at[index, column] = st.session_state[key]

    df.at[index, "review_notes"] = st.session_state.get(
        f"notes_{index}", ""
    )

    df.to_csv(OUTPUT_FILE, index=False)

    if advance:
        complete = all(
            df.at[index, column] in LABELS[1:]
            for column in LABEL_COLUMNS
        )

        if complete:
            st.session_state.record_index = min(
                index + 2, len(df)
            )
            st.session_state.message = "Annotation saved."
        else:
            st.session_state.message = (
                "Saved, but some questions remain unreviewed."
            )


if "message" in st.session_state:
    st.info(st.session_state.pop("message"))


with st.form(f"review_{index}"):

    for rule, details in RULES.items():
        title, guidance, fields = details

        with st.container(border=True):

            evidence, assessment = st.columns([1, 1])

            with evidence:
                st.markdown(f"**{rule} — {title}**")

                for field in fields:
                    value = record.get(field, "")

                    name = field.replace(
                        "_", " "
                    ).title()

                    if field == "eligibility_criteria":
                        with st.expander("Eligibility text"):
                            st.write(value or "Not reported")
                    else:
                        st.write(
                            f"**{name}:** "
                            f"{value or 'Not reported'}"
                        )

            with assessment:
                st.caption(guidance)

                previous = record[f"{rule}_label"]

                if previous not in LABELS:
                    previous = "UNREVIEWED"

                st.radio(
                    "Assessment",
                    LABELS,
                    index=LABELS.index(previous),
                    key=f"{rule}_{index}"
                )

    st.text_area(
        "Supporting evidence and review notes",
        value=record.get("review_notes", ""),
        key=f"notes_{index}"
    )

    left, right = st.columns(2)

    with left:
        st.form_submit_button(
            "Save Annotation",
            on_click=save_annotation
        )

    with right:
        st.form_submit_button(
            "Save & Next Record",
            type="primary",
            on_click=save_annotation,
            args=(True,)
        )