CREATE DATABASE IF NOT EXISTS users_db;
USE users_db;

CREATE TABLE users (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    role ENUM('RIDER', 'DRIVER')
);

INSERT INTO users VALUES
(1, 'Mohan', 'mohan@gmail.com', 'RIDER'),
(2, 'Rahul', 'rahul@gmail.com', 'DRIVER'),
(3, 'Sneh', 'sneh@gmail.com', 'RIDER'),
(4, 'Kiran', 'kiran@gmail.com', 'RIDER'),
(5, 'Harsh', 'Harsh@gmail.com', 'DRIVER'),
(6, 'Sujal', 'Sujal@gmail.com', 'RIDER'),
(7, 'Parth', 'Parth@gmail.com', 'DRIVER');
