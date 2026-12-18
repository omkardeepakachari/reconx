
import pandas as pd

def validate_transactions(df):
    issues = []

    required_columns = [
        "transaction_id",
        "amount",
        "date"
    ]

    for column in required_columns:
        if column not in df.columns:
            issues.append({
                "issue": "MISSING_COLUMN",
                "column": column
            })

    if any(column not in df.columns for column in required_columns):
        return pd.DataFrame(issues)

    # Missing transaction IDs
    missing_ids = df[df["transaction_id"].isna()]

    for index in missing_ids.index:
        issues.append({
            "row": index,
            "issue": "MISSING_TRANSACTION_ID"
        })

    # Missing amounts
    missing_amounts = df[df["amount"].isna()]

    for index in missing_amounts.index:
        issues.append({
            "row": index,
            "issue": "MISSING_AMOUNT"
        })

    # Negative amounts
    negative_amounts = df[df["amount"] < 0]

    for index in negative_amounts.index:
        issues.append({
            "row": index,
            "issue": "NEGATIVE_AMOUNT"
        })

    # Invalid dates
    invalid_dates = pd.to_datetime(
        df["date"],
        errors="coerce"
    ).isna()

    for index in df[invalid_dates].index:
        issues.append({
            "row": index,
            "issue": "INVALID_DATE"
        })

    # Duplicate transaction IDs
    duplicates = df[
        df["transaction_id"].duplicated(keep=False)
    ]

    for index in duplicates.index:
        issues.append({
            "row": index,
            "issue": "DUPLICATE_TRANSACTION_ID"
        })

    return pd.DataFrame(issues)
