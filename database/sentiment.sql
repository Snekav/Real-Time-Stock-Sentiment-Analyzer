CREATE DATABASE pulse;
USE pulse;
CREATE TABLE sentiment (
    id INT AUTO_INCREMENT PRIMARY KEY,
    ticker VARCHAR(10),
    sentiment VARCHAR(20),
    score FLOAT,
    timestamp DATETIME
);
SELECT * FROM sentiment
ORDER BY created_at DESC
LIMIT 5;
ALTER TABLE sentiment
ADD COLUMN created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP;

DESCRIBE sentiment;
SELECT * FROM sentiment
ORDER BY created_at DESC
LIMIT 5;
INSERT INTO sentiment (ticker, sentiment, score, timestamp)
VALUES
('AAPL', 'positive', 0.91, NOW()),
('TSLA', 'negative', 0.12, NOW()),
('GOOG', 'neutral', 0.55, NOW());


