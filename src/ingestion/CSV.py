import pandas as pd

def load_transactions(file_path):
    df = pd.read_csv(file_path)

    if df.empty:
        raise ValueError("CSV file is empty")

    print("CSV loaded successfully!")
    print("Total records:", len(df))

    return df
