import pandas as pd
from src.reconciliation_engine import reconcile_transactions


def test_matched_transaction():
    bank = pd.DataFrame({
        "transaction_id": ["TX001"],
        "amount": [1000]
    })

    payment = pd.DataFrame({
        "transaction_id": ["TX001"],
        "amount": [1000]
    })

    result = reconcile_transactions(bank, payment)

    assert result.iloc[0]["reconciliation_status"] == "MATCHED"


def test_missing_in_payment():
    bank = pd.DataFrame({
        "transaction_id": ["TX002"],
        "amount": [2000]
    })

    payment = pd.DataFrame({
        "transaction_id": [],
        "amount": []
    })

    result = reconcile_transactions(bank, payment)

    assert result.iloc[0]["reconciliation_status"] == "MISSING_IN_PAYMENT"


def test_missing_in_bank():
    bank = pd.DataFrame({
        "transaction_id": [],
        "amount": []
    })

    payment = pd.DataFrame({
        "transaction_id": ["TX003"],
        "amount": [3000]
    })

    result = reconcile_transactions(bank, payment)

    assert result.iloc[0]["reconciliation_status"] == "MISSING_IN_BANK"


def test_amount_mismatch():
    bank = pd.DataFrame({
        "transaction_id": ["TX004"],
        "amount": [5000]
    })

    payment = pd.DataFrame({
        "transaction_id": ["TX004"],
        "amount": [4500]
    })

    result = reconcile_transactions(bank, payment)

    assert result.iloc[0]["reconciliation_status"] == "AMOUNT_MISMATCH"
