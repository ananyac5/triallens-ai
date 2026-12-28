import os
from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px

from database import get_connection


st.set_page_config(
    page_title="TrialLens AI",
    page_icon="🔬",
    layout="wide"
)

st.markdown("""
<style>
.block-container {
    padding-top: 2rem;
    max-width: 1500px;
}
[data-testid="stMetric"] {
    background: white;
    border: 1px solid #DFE7EF;
    padding: 22px;
    border-radius: 14px;
}
[data-testid="stSidebar"] {
    background-color: #E8F0F7;
}
.hero {
    background: linear-gradient(120deg, #102A43, #086788);
    padding: 38px;
    border-radius: 16px;
    color: white;
    margin-bottom: 25px;
}
.hero h1 {
    color: white;
    font-size: 38px;
    margin: 0;
}
.hero p {
    color: #D8EDF5;
    font-size: 16px;
    margin-top: 12px;
}
</style>
""", unsafe_allow_html=True)


PALETTE = [
    "#0891B2",
    "#164E63",
    "#38BDF8",
    "#0D9488",
    "#64748B",
    "#6366F1",
    "#94A3B8",
    "#D97706"
]


@st.cache_data(ttl=600)
def query(sql):
    if os.getenv("TRIALLENS_DATA_MODE", "public") == "postgres":
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(sql)
                rows = cursor.fetchall()
                columns = [
                    column.name
                    for column in cursor.description
                ]
        return pd.DataFrame(rows, columns=columns)

    tables = {
        "SELECT * FROM trials;": "trials",
        "SELECT * FROM integrity_findings;": "integrity_findings",
        "SELECT * FROM locations;": "locations",
        "SELECT * FROM interventions;": "interventions",
        "SELECT * FROM trial_search_conditions;": "trial_search_conditions"
    }

    return pd.read_csv(
        Path("public_data") / f"{tables[sql]}.csv",
        keep_default_na=False,
        na_values=[""]
    )


def display_chart(fig):
    fig.update_layout(
        template="plotly_white",
        font_color="#14243A",
        paper_bgcolor="white",
        plot_bgcolor="white",
        margin=dict(l=25, r=25, t=50, b=25),
        legend_title_text=""
    )
    st.plotly_chart(fig, use_container_width=True)


def hero(title, description):
    st.markdown(
        f'<div class="hero"><h1>{title}</h1>'
        f'<p>{description}</p></div>',
        unsafe_allow_html=True
    )


try:
    trials = query("SELECT * FROM trials;")
    findings = query("SELECT * FROM integrity_findings;")
    locations = query("SELECT * FROM locations;")
    interventions = query("SELECT * FROM interventions;")
    search_conditions = query(
        "SELECT * FROM trial_search_conditions;"
    )

except Exception as error:
    st.error(f"Database connection failed: {error}")
    st.info("Start PostgreSQL and run main.py first.")
    st.stop()

if trials.empty:
    st.warning("No clinical trial records available.")
    st.stop()


flagged_ids = set(findings["nct_id"])

trials["flagged"] = trials["nct_id"].isin(flagged_ids)

trials["enrollment"] = pd.to_numeric(
    trials["enrollment"],
    errors="coerce"
)

total_trials = len(trials)
total_flagged = len(flagged_ids)
flag_rate = total_flagged / total_trials * 100

RULES = {
    "R001": "Missing stopping reason",
    "R002": "Uninformative stopping reason",
    "R003": "Recruiting trial without locations",
    "R004": "Missing enrollment",
    "R005": "Missing eligibility criteria",
    "R006": "Inconsistent age requirements",
    "R007": "Inconsistent trial dates",
    "R008": "Negative enrollment",
    "R009": "Withdrawn trial with positive actual enrollment"
}


# Sidebar navigation

st.sidebar.title("TrialLens AI")

st.sidebar.caption(
    "Clinical Trial Intelligence"
)

st.sidebar.divider()

page = st.sidebar.radio(
    "WORKSPACE",
    [
        "Overview",
        "Trial Explorer",
        "Data Integrity",
        "Geographic Intelligence",
        "Enrollment Analytics",
        "Eligibility Intelligence",
        "Research Evaluation"
    ]
)

st.sidebar.divider()

st.sidebar.caption("DATA SOURCE")
st.sidebar.write("ClinicalTrials.gov")

st.sidebar.caption("DATABASE")
st.sidebar.write(
    "PostgreSQL"
    if os.getenv("TRIALLENS_DATA_MODE") == "postgres"
    else "PostgreSQL-generated snapshot"
)

st.sidebar.caption("PROJECT STATUS")
st.sidebar.write("Research prototype")

st.sidebar.divider()

st.sidebar.markdown(
    "[GitHub Repository]"
    "(https://github.com/ananyac5/triallens-ai)"
)


# PAGE 1: Overview

if page == "Overview":

    hero(
        "Clinical Trial Intelligence",
        "Exploring clinical research through "
        "data integrity, transparency and analytics."
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Clinical Trials", f"{total_trials:,}")
    c2.metric("Study Locations", f"{len(locations):,}")
    c3.metric("Interventions", f"{len(interventions):,}")
    c4.metric("Integrity Flags", f"{len(findings):,}")

    st.subheader("Research Landscape")

    left, right = st.columns(2)

    with left:
        status_counts = (
            trials["status"]
            .value_counts()
            .rename_axis("Status")
            .reset_index(name="Trials")
        )

        fig = px.bar(
            status_counts,
            x="Trials",
            y="Status",
            orientation="h",
            title="Recruitment Status Distribution",
            color_discrete_sequence=["#0891B2"]
        )

        fig.update_yaxes(
            categoryorder="total ascending"
        )

        display_chart(fig)

    with right:
        study_counts = (
            trials["study_type"]
            .value_counts()
            .rename_axis("Study Type")
            .reset_index(name="Trials")
        )

        fig = px.pie(
            study_counts,
            names="Study Type",
            values="Trials",
            hole=0.65,
            title="Study Type Composition",
            color_discrete_sequence=PALETTE
        )

        display_chart(fig)

    st.subheader("Preliminary Research Findings")

    stopped = trials[
        trials["status"].isin([
            "TERMINATED",
            "WITHDRAWN",
            "SUSPENDED"
        ])
    ]

    missing_reasons = (
        stopped["why_stopped"].isna()
        | stopped["why_stopped"]
        .fillna("").str.strip().eq("")
    ).sum()

    missing_rate = (
        missing_reasons / len(stopped) * 100
        if len(stopped) else 0
    )

    a, b, c = st.columns(3)

    a.metric(
        "Flagged Trial Rate",
        f"{flag_rate:.2f}%"
    )

    b.metric(
        "Missing Stopping Reasons",
        f"{missing_rate:.2f}%"
    )

    c.metric(
        "Missing Enrollment",
        int(trials["enrollment"].isna().sum())
    )

    st.info(
        "These findings describe the collected search-based "
        "sample, not all registered clinical trials. "
        "Integrity flags require manual review."
    )


# PAGE 2: Trial Explorer

elif page == "Trial Explorer":

    hero(
        "Trial Explorer",
        "Search, filter and investigate individual "
        "clinical trial records."
    )

    search = st.text_input(
        "Search by NCT ID, title or sponsor"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        statuses = st.multiselect(
            "Recruitment status",
            sorted(trials["status"].dropna().unique())
        )

    with col2:
        study_types = st.multiselect(
            "Study type",
            sorted(trials["study_type"].dropna().unique())
        )

    with col3:
        conditions = st.multiselect(
            "Search condition",
            sorted(
                search_conditions[
                    "search_condition"
                ].dropna().unique()
            )
        )

    flagged_only = st.checkbox(
        "Show only flagged trials"
    )

    filtered = trials.copy()

    if search:
        mask = pd.Series(False, index=filtered.index)

        for field in ["nct_id", "title", "sponsor"]:
            mask |= filtered[field].fillna("").str.contains(
                search,
                case=False,
                regex=False
            )

        filtered = filtered[mask]

    if statuses:
        filtered = filtered[
            filtered["status"].isin(statuses)
        ]

    if study_types:
        filtered = filtered[
            filtered["study_type"].isin(study_types)
        ]

    if conditions:
        matching = search_conditions[
            search_conditions[
                "search_condition"
            ].isin(conditions)
        ]["nct_id"]

        filtered = filtered[
            filtered["nct_id"].isin(matching)
        ]

    if flagged_only:
        filtered = filtered[filtered["flagged"]]

    st.metric("Matching Trials", f"{len(filtered):,}")

    columns = [
        "nct_id",
        "title",
        "status",
        "study_type",
        "enrollment",
        "flagged"
    ]

    st.dataframe(
        filtered[columns],
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download filtered results",
        filtered[columns].to_csv(index=False),
        file_name="triallens_filtered_trials.csv",
        mime="text/csv"
    )

    if not filtered.empty:

        selected = st.selectbox(
            "Inspect individual trial",
            filtered["nct_id"].tolist()
        )

        record = trials[
            trials["nct_id"] == selected
        ].iloc[0]

        st.subheader(record["title"] or selected)

        st.link_button(
            "View ClinicalTrials.gov",
            f"https://clinicaltrials.gov/study/{selected}"
        )

        details = [
            "status",
            "sponsor",
            "study_type",
            "enrollment",
            "enrollment_type",
            "start_date",
            "completion_date",
            "minimum_age",
            "maximum_age"
        ]

        for field in details:
            value = record[field]
            st.write(
                f"**{field.replace('_', ' ').title()}:** "
                f"{value if pd.notna(value) else 'Not reported'}"
            )

        with st.expander("Eligibility Criteria"):
            st.write(
                record["eligibility_criteria"]
                or "Not reported"
            )

        st.subheader("Integrity Findings")

        trial_findings = findings[
            findings["nct_id"] == selected
        ]

        if trial_findings.empty:
            st.success(
                "No integrity flags detected by current rules."
            )
        else:
            st.dataframe(
                trial_findings[
                    ["rule_id", "category", "description"]
                ],
                hide_index=True,
                use_container_width=True
            )


# PAGE 3: Data Integrity

elif page == "Data Integrity":

    hero(
        "Data Integrity Intelligence",
        "Explainable detection of potential reporting "
        "and consistency issues."
    )

    a, b, c, d = st.columns(4)

    a.metric("Validation Rules", len(RULES))
    b.metric("Potential Issues", len(findings))
    c.metric("Flagged Trials", total_flagged)
    d.metric("Flag Rate", f"{flag_rate:.2f}%")

    counts = (
        findings["rule_id"]
        .value_counts()
        .reindex(RULES.keys(), fill_value=0)
    )

    rule_data = pd.DataFrame({
        "Rule": counts.index,
        "Issues": counts.values
    })

    rule_data["Description"] = rule_data["Rule"].map(
        RULES
    )

    fig = px.bar(
        rule_data,
        x="Rule",
        y="Issues",
        hover_data=["Description"],
        title="Integrity Findings by Validation Rule",
        color_discrete_sequence=["#0891B2"]
    )

    display_chart(fig)

    st.subheader("Validation Rule Library")

    st.dataframe(
        rule_data,
        hide_index=True,
        use_container_width=True
    )

    st.subheader("Flagged Clinical Trial Records")

    merged = findings.merge(
        trials[["nct_id", "title", "status"]],
        on="nct_id",
        how="left"
    )

    selected_rules = st.multiselect(
        "Filter by validation rule",
        list(RULES.keys())
    )

    if selected_rules:
        merged = merged[
            merged["rule_id"].isin(selected_rules)
        ]

    st.dataframe(
        merged[
            [
                "nct_id",
                "title",
                "status",
                "rule_id",
                "category",
                "description"
            ]
        ],
        hide_index=True,
        use_container_width=True
    )

    st.download_button(
        "Download integrity report",
        merged.to_csv(index=False),
        file_name="triallens_integrity_report.csv",
        mime="text/csv"
    )

    st.warning(
        "A flag is a potential reporting issue, "
        "not a confirmed clinical or regulatory error. "
        "An unflagged record is not necessarily error-free."
    )


# PAGE 4: Geographic Intelligence

elif page == "Geographic Intelligence":

    hero(
        "Geographic Intelligence",
        "Explore the global distribution of "
        "registered clinical trial locations."
    )

    country_data = (
        locations.dropna(subset=["country"])
        .groupby("country")
        .agg(
            Locations=("location_id", "count"),
            Trials=("nct_id", "nunique")
        )
        .reset_index()
    )

    a, b, c = st.columns(3)

    a.metric("Countries", len(country_data))
    b.metric("Listed Locations", f"{len(locations):,}")
    c.metric(
        "Trials With Locations",
        f"{locations['nct_id'].nunique():,}"
    )

    fig = px.choropleth(
        country_data,
        locations="country",
        locationmode="country names",
        color="Locations",
        hover_name="country",
        hover_data=["Trials"],
        color_continuous_scale="Teal",
        title="Global Clinical Trial Location Distribution"
    )

    display_chart(fig)

    top_countries = country_data.nlargest(
        15, "Trials"
    )

    fig = px.bar(
        top_countries,
        x="Trials",
        y="country",
        orientation="h",
        title="Top Countries by Unique Clinical Trials",
        color_discrete_sequence=["#0891B2"]
    )

    fig.update_yaxes(
        categoryorder="total ascending"
    )

    display_chart(fig)

    st.dataframe(
        country_data.sort_values(
            "Trials", ascending=False
        ),
        hide_index=True,
        use_container_width=True
    )

    st.caption(
        "Listed locations do not necessarily indicate "
        "current recruitment availability. Geographic "
        "distribution alone does not establish accessibility."
    )


# PAGE 5: Enrollment Analytics

elif page == "Enrollment Analytics":

    hero(
        "Enrollment Analytics",
        "Investigate participant enrollment, "
        "study designs and intervention patterns."
    )

    actual = trials[
        (trials["enrollment_type"] == "ACTUAL")
        & trials["enrollment"].notna()
        & (trials["enrollment"] >= 0)
    ].copy()

    a, b, c = st.columns(3)

    a.metric("Actual Enrollment Records", len(actual))

    b.metric(
        "Median Enrollment",
        f"{actual['enrollment'].median():,.0f}"
        if not actual.empty else "N/A"
    )

    c.metric(
        "Estimated Enrollment Records",
        int(
            trials["enrollment_type"]
            .eq("ESTIMATED").sum()
        )
    )

    left, right = st.columns(2)

    with left:

        fig = px.histogram(
            actual,
            x="enrollment",
            nbins=50,
            log_y=True,
            title="Actual Enrollment Distribution",
            color_discrete_sequence=["#0891B2"]
        )

        display_chart(fig)

    with right:

        intervention_counts = (
            interventions["intervention_type"]
            .value_counts()
            .rename_axis("Intervention Type")
            .reset_index(name="Records")
        )

        fig = px.pie(
            intervention_counts,
            names="Intervention Type",
            values="Records",
            hole=0.55,
            title="Intervention Composition",
            color_discrete_sequence=PALETTE
        )

        display_chart(fig)

    st.subheader("Enrollment Statistics by Study Type")

    enrollment_summary = (
        actual.groupby("study_type")["enrollment"]
        .agg(["count", "mean", "median", "min", "max"])
        .round(2)
        .reset_index()
    )

    st.dataframe(
        enrollment_summary,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Actual and estimated enrollment are analyzed "
        "separately. Enrollment counts are trial-level "
        "reports, not verified unique patient counts."
    )



# PAGE 7: NLP Eligibility Intelligence

elif page == "Eligibility Intelligence":

    hero(
        "Eligibility Intelligence",
        "Natural language processing for explainable "
        "clinical trial age discrepancy detection."
    )

    nlp_path = Path("public_data/nlp_findings.csv")

    if not nlp_path.exists():
        st.info("NLP analysis results are not available yet.")
    else:
        nlp = pd.read_csv(nlp_path)

        a, b, c, d = st.columns(4)

        a.metric("Trials Analyzed", f"{total_trials:,}")
        b.metric("Potential Discrepancies", len(nlp))
        c.metric("Unique Trials Flagged", nlp["nct_id"].nunique())
        d.metric(
            "NLP Flag Rate",
            f"{nlp['nct_id'].nunique() / total_trials * 100:.2f}%"
        )

        st.subheader("NLP Analysis Architecture")

        st.markdown("""
        1. Extract written inclusion criteria.
        2. Identify explicit age-related language.
        3. Extract candidate numerical age boundaries.
        4. Compare against structured registry fields.
        5. Flag potential discrepancies for manual review.
        """)

        left, right = st.columns(2)

        with left:
            bounds = (
                nlp["age_bound"]
                .value_counts()
                .rename_axis("Age Bound")
                .reset_index(name="Findings")
            )

            fig = px.bar(
                bounds,
                x="Age Bound",
                y="Findings",
                title="Discrepancies by Age Bound",
                color_discrete_sequence=["#0891B2"]
            )

            display_chart(fig)

        with right:
            fig = px.scatter(
                nlp,
                x="structured_age",
                y="extracted_age",
                color="age_bound",
                hover_name="nct_id",
                title="Structured vs. Extracted Age",
                labels={
                    "structured_age": "Registry Age (Years)",
                    "extracted_age": "Text Age (Years)"
                },
                color_discrete_sequence=PALETTE
            )

            fig.add_shape(
                type="line",
                x0=0, y0=0,
                x1=120, y1=120,
                line=dict(
                    color="#94A3B8",
                    dash="dash"
                )
            )

            display_chart(fig)

        st.subheader("Potential Eligibility Discrepancies")

        selected_bound = st.multiselect(
            "Filter by age boundary",
            ["minimum", "maximum"]
        )

        filtered = nlp.copy()

        if selected_bound:
            filtered = filtered[
                filtered["age_bound"].isin(selected_bound)
            ]

        st.dataframe(
            filtered,
            hide_index=True,
            use_container_width=True
        )

        st.download_button(
            "Download NLP findings",
            filtered.to_csv(index=False),
            file_name="triallens_nlp_findings.csv",
            mime="text/csv"
        )

        if not filtered.empty:
            selected = st.selectbox(
                "Inspect flagged trial",
                filtered["nct_id"].unique()
            )

            st.link_button(
                "Review Original Registry Record",
                f"https://clinicaltrials.gov/study/{selected}"
            )

        st.subheader("Model Limitations")

        st.warning(
            "This module uses rule-based NLP, not a trained "
            "machine learning model or large language model. "
            "Age differences may reflect subgroup-specific "
            "requirements or legitimate eligibility restrictions. "
            "All findings require contextual review."
        )

        st.caption(
            "Raw eligibility text is excluded from "
            "the public dataset for privacy protection."
        )


# PAGE 6: Research Evaluation

elif page == "Research Evaluation":

    hero(
        "Research & Evaluation",
        "Transparent methodology, reproducibility "
        "and scientific validation."
    )

    st.subheader("Research Objective")

    st.write(
        "TrialLens AI investigates the completeness, "
        "consistency and interpretability of publicly "
        "available clinical trial registry information."
    )

    st.subheader("Evaluation Methodology")

    st.markdown("""
    - Stratified sampling of flagged and unflagged records.
    - Independent manual review using defined criteria.
    - Separate pilot and formal evaluation records.
    - Rule-level error analysis.
    - Sampling-adjusted performance estimation.
    """)

    a, b, c = st.columns(3)

    a.metric("Precision", "Pending")
    b.metric("Recall", "Pending")
    c.metric("F1 Score", "Pending")

    st.info(
        "Formal manual evaluation is in progress. "
        "Performance metrics will be published after "
        "the reference annotations are completed."
    )

    st.subheader("Current Engineering Milestones")

    st.markdown("""
    - ClinicalTrials.gov REST API integration
    - Automated ETL pipeline
    - PostgreSQL relational database
    - Nine deterministic validation rules
    - Synthetic validation tests
    - GitHub Actions continuous integration
    - Reproducible local data snapshots
    - Interactive clinical trial analytics
    """)

    st.subheader("Research Limitations")

    st.markdown("""
    - The dataset is a search-based sample.
    - Automated flags require contextual review.
    - Missing values may be legitimate.
    - Detection accuracy has not yet been established.
    - No causal or regulatory conclusions are made.
    - This application is not a clinical decision tool.
    """)


st.divider()

st.caption(
    "TrialLens AI · Clinical Trial Data Intelligence · "
    "Developed by Sai Ananya Chintalapati"
)


st.sidebar.divider()
st.sidebar.caption("BUSINESS INTELLIGENCE")

st.sidebar.link_button(
    "Explore Tableau Dashboard",
    "https://public.tableau.com/app/profile/sai.ananya.chintalapati/viz/TrialLensAI-GlobalClinicalTrialIntelligence/TrialLensAIGlobalClinicalTrialIntelligence"
)

st.sidebar.caption(
    "Interactive geographic analytics and country rankings."
)

