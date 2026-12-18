ReconX Data Dictionary

Bank Transactions

Column| Data Type| Description
transaction_id| VARCHAR(50)| Unique transaction identifier
transaction_date| DATE| Date of the transaction
account_id| VARCHAR(50)| Bank account reference
description| TEXT| Transaction narration
amount| NUMERIC(12,2)| Transaction amount
transaction_type| VARCHAR(20)| Debit or credit
currency| VARCHAR(3)| Currency code
status| VARCHAR(30)| Transaction status
reference_id| VARCHAR(100)| Bank reference number
source| VARCHAR(50)| Source of the data

Payment Gateway Transactions

Column| Data Type| Description
payment_id| VARCHAR(50)| Unique payment identifier
transaction_id| VARCHAR(50)| Transaction reference
payment_date| DATE| Payment date
merchant_id| VARCHAR(50)| Merchant identifier
amount| NUMERIC(12,2)| Payment amount
currency| VARCHAR(3)| Currency code
payment_method| VARCHAR(30)| Payment method
status| VARCHAR(30)| Payment status
gateway_reference| VARCHAR(100)| Gateway reference number
source| VARCHAR(50)| Source of the data

Notes

- Amounts use NUMERIC to avoid floating-point money errors.
- Transaction IDs are used for reconciliation.
- Real customer financial data must be handled securely.
- The schema will evolve as ReconX develops. 
