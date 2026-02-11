CREATE DATABASE IF NOT EXISTS payments_db;
USE payments_db;

CREATE TABLE payments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    ride_id VARCHAR(100),
    user_id INT,
    amount DOUBLE,
    status VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
