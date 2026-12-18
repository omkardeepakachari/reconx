import pandas as pd


def reconcile_transactions(bank_df, payment_df):

    result = pd.merge(
        bank_df,
        payment_df,
        on="transaction_id",
        how="outer",
        suffixes=("_bank", "_payment"),
        indicator=True
    )

    result["reconciliation_status"] = "MATCHED"

    result.loc[
        result["_merge"] == "left_only",
        "reconciliation_status"
    ] = "MISSING_IN_PAYMENT"

    result.loc[
        result["_merge"] == "right_only",
        "reconciliation_status"
    ] = "MISSING_IN_BANK"

    matched = result["_merge"] == "both"

    amount_mismatch = (
        result["amount_bank"] != result["amount_payment"]
    )

    result.loc[
        matched & amount_mismatch,
        "reconciliation_status"
    ] = "AMOUNT_MISMATCH"

    return result
  
