import os
import pandas as pd
import psycopg


TRIAL_COLUMNS = [
    "nct_id",
    "title",
    "status",
    "why_stopped",
    "start_date",
    "completion_date",
    "last_updated",
    "first_posted",
    "sponsor",
    "study_type",
    "enrollment",
    "enrollment_type",
    "minimum_age",
    "maximum_age",
    "sex",
    "eligibility_criteria",
    "start_date_type",
    "completion_date_type"
]


def get_connection():
    return psycopg.connect(
        os.getenv("DATABASE_URL", "dbname=triallens")
    )


def clean_value(value):
    if pd.isna(value):
        return None

    if hasattr(value, "item"):
        return value.item()

    return value


def as_list(value):
    if isinstance(value, list):
        return value
    return []


def save_to_database(raw_df, clean_df, issues_df):
    if clean_df.empty:
        raise ValueError("Cannot load an empty dataset.")

    trial_rows = []
    condition_links = set()
    location_rows = []
    intervention_rows = []
    phase_rows = set()
    search_rows = set()

    # Prepare the unique clinical trial records.
    for record in clean_df.to_dict("records"):
        nct_id = record["nct_id"]

        values = [
            clean_value(record.get(column))
            for column in TRIAL_COLUMNS
        ]

        enrollment_index = TRIAL_COLUMNS.index("enrollment")

        if values[enrollment_index] is not None:
            enrollment = values[enrollment_index]

            if int(enrollment) != enrollment:
                raise ValueError(
                    f"Non-integer enrollment for {nct_id}"
                )

            values[enrollment_index] = int(enrollment)

        trial_rows.append(tuple(values))

        # Medical conditions
        for condition in as_list(record.get("conditions")):
            if condition and condition.strip():
                condition_links.add(
                    (nct_id, condition.strip())
                )

        # Trial phases
        for phase in as_list(record.get("phases")):
            phase_rows.add((nct_id, phase))

        # Study locations
        for location in as_list(record.get("locations")):
            geo = location.get("geoPoint") or {}

            location_rows.append((
                nct_id,
                location.get("facility"),
                location.get("city"),
                location.get("state"),
                location.get("country"),
                location.get("zip"),
                geo.get("lat"),
                geo.get("lon")
            ))

        # Interventions
        for intervention in as_list(record.get("interventions")):
            intervention_rows.append((
                nct_id,
                intervention.get("type"),
                intervention.get("name"),
                intervention.get("description")
            ))

    # Preserve search relationships before deduplication.
    valid_trial_ids = set(clean_df["nct_id"])

    for record in raw_df.to_dict("records"):
        nct_id = record["nct_id"]
        search_condition = record.get("search_condition")

        if (
            nct_id in valid_trial_ids
            and pd.notna(search_condition)
            and search_condition
        ):
            search_rows.add((nct_id, search_condition))

    # Prepare integrity findings.
    finding_columns = [
        "nct_id",
        "rule_id",
        "category",
        "field",
        "severity",
        "description"
    ]

    finding_rows = [
        tuple(clean_value(record.get(column))
              for column in finding_columns)
        for record in issues_df.to_dict("records")
    ]

    condition_names = sorted({
        name for _, name in condition_links
    })

    # Load the complete snapshot in one transaction.
    with get_connection() as conn:
        with conn.cursor() as cursor:

            # Replace the previous TrialLens snapshot.
            # Foreign keys cascade to dependent tables.
            cursor.execute("DELETE FROM trials;")
            cursor.execute("DELETE FROM conditions;")

            # Insert parent trial records.
            columns = ", ".join(TRIAL_COLUMNS)
            placeholders = ", ".join(
                ["%s"] * len(TRIAL_COLUMNS)
            )

            cursor.executemany(
                f"INSERT INTO trials ({columns}) "
                f"VALUES ({placeholders})",
                trial_rows
            )

            # Insert unique medical conditions.
            cursor.executemany(
                """
                INSERT INTO conditions (condition_name)
                VALUES (%s)
                ON CONFLICT (condition_name) DO NOTHING
                """,
                [(name,) for name in condition_names]
            )

            cursor.execute(
                "SELECT condition_id, condition_name "
                "FROM conditions;"
            )

            condition_map = {
                name: condition_id
                for condition_id, name in cursor.fetchall()
            }

            cursor.executemany(
                """
                INSERT INTO trial_conditions
                (nct_id, condition_id)
                VALUES (%s, %s)
                """,
                [
                    (nct_id, condition_map[name])
                    for nct_id, name in sorted(condition_links)
                ]
            )

            # Insert study locations.
            cursor.executemany(
                """
                INSERT INTO locations (
                    nct_id, facility, city, state,
                    country, postal_code, latitude, longitude
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """,
                location_rows
            )

            # Insert interventions.
            cursor.executemany(
                """
                INSERT INTO interventions (
                    nct_id, intervention_type,
                    intervention_name, description
                )
                VALUES (%s, %s, %s, %s)
                """,
                intervention_rows
            )

            # Insert trial phases.
            cursor.executemany(
                """
                INSERT INTO trial_phases (nct_id, phase)
                VALUES (%s, %s)
                """,
                sorted(phase_rows)
            )

            # Insert search-condition relationships.
            cursor.executemany(
                """
                INSERT INTO trial_search_conditions
                (nct_id, search_condition)
                VALUES (%s, %s)
                """,
                sorted(search_rows)
            )

            # Insert integrity findings.
            cursor.executemany(
                """
                INSERT INTO integrity_findings (
                    nct_id, rule_id, category,
                    field, severity, description
                )
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                finding_rows
            )

    print("\nPostgreSQL Database Load Complete!")


def summarize_database():
    tables = [
        "trials",
        "conditions",
        "trial_conditions",
        "locations",
        "interventions",
        "integrity_findings",
        "trial_phases",
        "trial_search_conditions"
    ]

    print("\nDatabase Summary:")

    with get_connection() as conn:
        with conn.cursor() as cursor:
            for table in tables:
                query = psycopg.sql.SQL(
                    "SELECT COUNT(*) FROM {}"
                ).format(psycopg.sql.Identifier(table))

                cursor.execute(query)
                count = cursor.fetchone()[0]

                print(f"{table}: {count:,}")


def test_connection():
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT current_database();")
            print(
                f"Connected to database: {cursor.fetchone()[0]}"
            )


if __name__ == "__main__":
    test_connection()
    summarize_database()