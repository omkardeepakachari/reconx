
import pandas as pd


def validate_transactions(df):
    """
    Check financial transactions for basic data quality issues.
    """

    required_columns = [
        "transaction_id",
        "amount",
        "transaction_date"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    report = df.copy()

    report["missing_values"] = (
        report[required_columns].isnull().any(axis=1)
    )

    report["duplicate_transaction_id"] = (
        report["transaction_id"].duplicated(keep=False)
    )

    report["invalid_amount"] = (
        pd.to_numeric(report["amount"], errors="coerce").isnull()
    )

    report["invalid_date"] = (
        pd.to_datetime(
            report["transaction_date"],
            errors="coerce"
        ).isnull()
    )

    report["quality_status"] = "PASS"

    problem_rows = (
        report["missing_values"]
        | report["duplicate_transaction_id"]
        | report["invalid_amount"]
        | report["invalid_date"]
    )

    report.loc[problem_rows, "quality_status"] = "REVIEW"

    return report
