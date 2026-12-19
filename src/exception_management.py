import pandas as pd

def generate_exception_report(result):
    exception_statuses = [
        "MISSING_IN_BANK",
        "MISSING_IN_PAYMENT",
        "AMOUNT_MISMATCH"
    ]

    exceptions = result[
        result["reconciliation_status"].isin(exception_statuses)
    ].copy()

    exceptions["exception_priority"] = "MEDIUM"

    exceptions.loc[
        exceptions["reconciliation_status"] == "AMOUNT_MISMATCH",
        "exception_priority"
    ] = "HIGH"

    exceptions["investigation_status"] = "OPEN"

    return exceptions
