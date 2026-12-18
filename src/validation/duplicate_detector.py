import pandas as pd


def detect_duplicates(df, column="transaction_id"):
    """
    Identify duplicate transaction records.
    Preserve original records.
    """

    if column not in df.columns:
        raise ValueError(f"Column '{column}' not found")

    duplicates = df[
        df.duplicated(subset=[column], keep=False)
    ].copy()

    return duplicates
