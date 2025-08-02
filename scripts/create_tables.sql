-- Use the created database
USE customer_support_db;

-- Table to hold new, unseen queries that need classification
CREATE TABLE IF NOT EXISTS customer_queries (
    id INT AUTO_INCREMENT PRIMARY KEY,
    query_text VARCHAR(1024) NOT NULL,
    processed BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table to store the model's predictions
CREATE TABLE IF NOT EXISTS query_predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    original_query_id INT,
    query_text VARCHAR(1024),
    predicted_intent VARCHAR(255),
    predicted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (original_query_id) REFERENCES customer_queries(id)
);