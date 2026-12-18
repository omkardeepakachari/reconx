
import pandas as pd

from src.validation.transaction_validator import validate_transactions


def test_valid_transactions_pass():
    df = pd.DataFrame({
        "transaction_id": ["TX001", "TX002"],
        "amount": [590, 1200],
        "transaction_date": ["2026-12-17", "2026-12-18"]
    })

    result = validate_transactions(df)

    assert all(result["quality_status"] == "PASS")


def test_duplicate_transaction_is_reviewed():
    df = pd.DataFrame({
        "transaction_id": ["TX001", "TX001"],
        "amount": [590, 590],
        "transaction_date": ["2026-12-17", "2026-12-17"]
    })

    result = validate_transactions(df)

    assert all(
        result["quality_status"] == "REVIEW"
    )
