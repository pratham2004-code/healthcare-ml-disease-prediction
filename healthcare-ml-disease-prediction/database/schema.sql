CREATE DATABASE healthcare;
USE healthcare;

CREATE TABLE predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    age FLOAT,
    bp FLOAT,
    glucose FLOAT,
    bmi FLOAT,
    prediction INT
);
