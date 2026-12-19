
import pandas as pd

def validate_transactions(df):
    errors = []

    required_columns = ["transaction_id", "amount"]

    for column in required_columns:
        if column not in df.columns:
            errors.append(f"Missing column: {column}")

    if errors:
        return errors

    if df["transaction_id"].isnull().any():
        errors.append("Missing transaction IDs found")

    if df["amount"].isnull().any():
        errors.append("Missing transaction amounts found")

    if (df["amount"] < 0).any():
        errors.append("Negative transaction amounts found")

    if df["transaction_id"].duplicated().any():
        errors.append("Duplicate transaction IDs found")

    return errors
    
