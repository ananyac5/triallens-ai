import re
import pandas as pd
from pathlib import Path

path = Path("public_data/trials.csv")
df = pd.read_csv(path, dtype=str, keep_default_na=False)

email_pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

phone_pattern = (
    r"(?<!\w)(?:\+\d{1,3}[\s.-]?)?"
    r"(?:\(\d{3}\)|\d{3})[\s.-]?"
    r"\d{3}[\s.-]\d{4}(?!\w)"
)

for column in df.columns:
    df[column] = df[column].apply(
        lambda value: re.sub(
            email_pattern, "[EMAIL REDACTED]", value
        )
    )
    df[column] = df[column].apply(
        lambda value: re.sub(
            phone_pattern, "[PHONE REDACTED]", value
        )
    )

df.to_csv(path, index=False)

print("Privacy screening complete!")
print(f"Clinical trial records preserved: {len(df)}")
