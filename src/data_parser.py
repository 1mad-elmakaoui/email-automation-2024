import re

import pandas as pd


EMAIL_PATTERN = re.compile(
    r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
)


REQUIRED_COLUMNS = {
    "name",
    "email",
    "department",
    "deadline",
    "template",
}


def load_recipients(path: str) -> pd.DataFrame:
    """
    Load and validate recipient information from CSV.
    """

    df = pd.read_csv(path)

    missing = REQUIRED_COLUMNS - set(df.columns)

    if missing:
        raise ValueError(
            "Missing required columns: "
            + ", ".join(sorted(missing))
        )

    df = df.copy()

    # Clean string columns
    for column in [
        "name",
        "email",
        "department",
        "deadline",
        "template",
    ]:
        df[column] = (
            df[column]
            .fillna("")
            .astype(str)
            .str.strip()
        )

    # Remove rows without email
    df = df[df["email"] != ""]

    # Validate email addresses
    valid_mask = df["email"].apply(
        lambda email: bool(EMAIL_PATTERN.match(email))
    )

    invalid_emails = df.loc[
        ~valid_mask, "email"
    ].tolist()

    if invalid_emails:
        raise ValueError(
            f"Invalid email address(es): {invalid_emails}"
        )

    # Normalize template names
    df["template"] = df["template"].str.lower()

    return df