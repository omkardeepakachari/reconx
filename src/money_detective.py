
from decimal import Decimal


def investigate_amount(bank_amount, payment_amount):
    bank = Decimal(str(bank_amount))
    payment = Decimal(str(payment_amount))

    difference = bank - payment

    if difference == Decimal("0"):
        status = "MATCHED"
        explanation = "No discrepancy found."
    elif difference > 0:
        status = "AMOUNT_MISMATCH"
        explanation = (
            f"Bank amount is ₹{difference} higher "
            "than payment amount."
        )
    else:
        status = "AMOUNT_MISMATCH"
        explanation = (
            f"Bank amount is ₹{abs(difference)} lower "
            "than payment amount."
        )

    return {
        "difference": str(difference),
        "status": status,
        "explanation": explanation
    }
