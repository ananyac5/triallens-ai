import re
import pandas as pd



MINIMUM_PATTERNS = [
    r"(?:minimum age of|aged at least|age of at least)\s+(\d{1,3})\s*years?",
    r"\b(?:aged?|ages)\s+(\d{1,3})\s*years?\s*(?:or older|or above|and older|and above)",
    r"\b(\d{1,3})\s*years?\s*of age\s*(?:or older|or above|and older|and above)",
    r"\b(?:age[d]?)\s*(?:>=|≥)\s*(\d{1,3})"
]

MAXIMUM_PATTERNS = [
    r"(?:maximum age of|aged at most|age of at most)\s+(\d{1,3})\s*years?",
    r"\b(?:aged?|ages)\s+(\d{1,3})\s*years?\s*(?:or younger|or below|and younger)",
    r"\b(\d{1,3})\s*years?\s*of age\s*(?:or younger|or below|and younger)",
    r"\b(?:age[d]?)\s*(?:<=|≤)\s*(\d{1,3})"
]

RANGE_PATTERN = (
    r"\b(?:aged?|ages)\s*(?:between\s*)?"
    r"(\d{1,3})\s*(?:-|–|—|to|and)\s*"
    r"(\d{1,3})\s*years?"
)


def structured_age_years(value):
    if pd.isna(value):
        return None

    match = re.fullmatch(
        r"(\d+)\s+years?",
        str(value).strip(),
        re.IGNORECASE
    )

    return int(match.group(1)) if match else None


def inclusion_text(text):
    if pd.isna(text):
        return ""

    text = str(text)

    match = re.search(
        r"\bInclusion\s+Criteria\b\s*:?",
        text,
        re.IGNORECASE
    )

    if not match:
        return ""

    text = text[match.end():]

    return re.split(
        r"\bExclusion\s+Criteria\b",
        text,
        maxsplit=1,
        flags=re.IGNORECASE
    )[0]


def extract_age_requirements(text):
    candidates = []

    text = inclusion_text(text)

    for pattern in MINIMUM_PATTERNS:
        for match in re.finditer(pattern, text, re.IGNORECASE):
            candidates.append((
                "minimum",
                int(match.group(1))
            ))

    for pattern in MAXIMUM_PATTERNS:
        for match in re.finditer(pattern, text, re.IGNORECASE):
            candidates.append((
                "maximum",
                int(match.group(1))
            ))

    for match in re.finditer(
        RANGE_PATTERN,
        text,
        re.IGNORECASE
    ):
        candidates.extend([
            ("minimum", int(match.group(1))),
            ("maximum", int(match.group(2)))
        ])

    return sorted(set(
        (kind, age)
        for kind, age in candidates
        if 0 <= age <= 120
    ))


def analyze_eligibility(trials):
    findings = []

    for record in trials.to_dict("records"):
        candidates = extract_age_requirements(
            record.get("eligibility_criteria")
        )

        for kind in ["minimum", "maximum"]:
            ages = {
                age for bound, age in candidates
                if bound == kind
            }

            # Avoid comparing ambiguous textual bounds.
            if len(ages) != 1:
                continue

            extracted_age = next(iter(ages))

            structured_age = structured_age_years(
                record.get(f"{kind}_age")
            )

            if structured_age is None:
                continue

            if extracted_age != structured_age:
                findings.append({
                    "nct_id": record["nct_id"],
                    "rule_id": "R010",
                    "age_bound": kind,
                    "structured_age": structured_age,
                    "extracted_age": extracted_age,
                    "severity": "Review",
                    "description": (
                        f"Possible {kind} age discrepancy: "
                        f"registry field reports {structured_age} "
                        f"years; inclusion text contains a "
                        f"candidate bound of {extracted_age} years."
                    )
                })

    return pd.DataFrame(
        findings,
        columns=[
            "nct_id",
            "rule_id",
            "age_bound",
            "structured_age",
            "extracted_age",
            "severity",
            "description"
        ]
    )
