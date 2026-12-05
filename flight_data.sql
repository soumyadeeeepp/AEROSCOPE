CREATE DATABASE  flight_data;
USE flight_data;
CREATE TABLE  flights (
    id INT AUTO_INCREMENT PRIMARY KEY,
    flight_number VARCHAR(10) NOT NULL,
    latitude FLOAT,
    longitude FLOAT,
    altitude INT,
    speed INT,
    departure VARCHAR(100),
    arrival VARCHAR(100),
    status VARCHAR(20),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
