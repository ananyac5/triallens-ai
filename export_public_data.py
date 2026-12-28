from pathlib import Path

import pandas as pd

from database import get_connection


OUTPUT_DIR = Path("public_data")

QUERIES = {
    "trials": """
        SELECT
            nct_id, title, status, why_stopped,
            start_date, completion_date,
            last_updated, first_posted,
            sponsor, study_type, enrollment,
            enrollment_type, minimum_age,
            maximum_age, sex, eligibility_criteria,
            start_date_type, completion_date_type
        FROM trials
    """,

    "integrity_findings": """
        SELECT
            finding_id, nct_id, rule_id,
            category, field, severity, description
        FROM integrity_findings
    """,

    "locations": """
        SELECT
            location_id, nct_id, country
        FROM locations
    """,

    "interventions": """
        SELECT
            intervention_id, nct_id, intervention_type
        FROM interventions
    """,

    "trial_search_conditions": """
        SELECT nct_id, search_condition
        FROM trial_search_conditions
    """
}


def export_public_data():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with get_connection() as conn:
        with conn.cursor() as cursor:

            cursor.execute(
                "SET TRANSACTION ISOLATION LEVEL "
                "REPEATABLE READ, READ ONLY"
            )

            for table, query in QUERIES.items():

                cursor.execute(query)

                columns = [
                    column.name
                    for column in cursor.description
                ]

                df = pd.DataFrame(
                    cursor.fetchall(),
                    columns=columns
                )

                df.to_csv(
                    OUTPUT_DIR / f"{table}.csv",
                    index=False
                )

                print(
                    f"Exported {table}: {len(df):,} rows"
                )

    print("\nPublic data export complete!")


if __name__ == "__main__":
    export_public_data()