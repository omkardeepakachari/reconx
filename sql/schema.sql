
CREATE TABLE IF NOT EXISTS bank_transactions (
    transaction_id VARCHAR(50) PRIMARY KEY,
    transaction_date DATE NOT NULL,
    account_id VARCHAR(50),
    description TEXT,
    amount NUMERIC(12, 2) NOT NULL,
    transaction_type VARCHAR(20),
    currency VARCHAR(3) DEFAULT 'INR',
    status VARCHAR(30),
    reference_id VARCHAR(100),
    source VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS payment_gateway_transactions (
    payment_id VARCHAR(50) PRIMARY KEY,
    transaction_id VARCHAR(50),
    payment_date DATE NOT NULL,
    merchant_id VARCHAR(50),
    amount NUMERIC(12, 2) NOT NULL,
    currency VARCHAR(3) DEFAULT 'INR',
    payment_method VARCHAR(30),
    status VARCHAR(30),
    gateway_reference VARCHAR(100),
    source VARCHAR(50)
);
