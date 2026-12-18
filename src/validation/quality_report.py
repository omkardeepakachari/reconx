
import pandas as pd
from src.validation.data_quality import validate_transactions


def generate_quality_report(df, output_file="reconx_quality_report.csv"):
    issues = validate_transactions(df)

    total_records = len(df)
    total_issues = len(issues)

    if total_records == 0:
        quality_score = 100
    else:
        quality_score = max(
            0,
            round(100 - (total_issues / total_records * 100), 2)
        )

    summary = pd.DataFrame({
        "metric": [
            "Total Records",
            "Total Issues",
            "Data Quality Score"
        ],
        "value": [
            total_records,
            total_issues,
            quality_score
        ]
    })

    issues.to_csv(output_file, index=False)

    summary.to_csv(
        "reconx_quality_summary.csv",
        index=False
    )

    return issues, summary
