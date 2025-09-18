-- Create database if it doesn't exist
CREATE DATABASE IF NOT EXISTS taxibookingsystem;

-- Use the database
USE taxibookingsystem;

-- Create Users table to store customer/driver/admin information
CREATE TABLE IF NOT EXISTS Users (
    id INT PRIMARY KEY AUTO_INCREMENT,  
    name VARCHAR(100) NOT NULL,         
    email VARCHAR(100) NOT NULL UNIQUE, 
    password VARCHAR(255) NOT NULL, 
    phone VARCHAR(15) NOT NULL
);
desc users;
-- Create Bookings table to store taxi booking information
CREATE TABLE IF NOT EXISTS Bookings (
    booking_id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    driver_id INT, -- New field to link to the driver
    from_location TEXT NOT NULL,
    to_location TEXT NOT NULL,
    booking_date DATE NOT NULL,
    booking_time TIME NOT NULL,
    payment_type ENUM('Cash', 'Online') NOT NULL,
    status ENUM('Pending', 'In Progress', 'Completed', 'Canceled') DEFAULT 'Pending', -- Status of the booking
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES Users(id),
    FOREIGN KEY (driver_id) REFERENCES Driver(id)
);
desc Bookings;

-- Create Drivers table for driver-related data with password
CREATE TABLE Driver (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    contact_number VARCHAR(10) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    license_number VARCHAR(50) NOT NULL UNIQUE,
    vehicle_registration_number VARCHAR(50) NOT NULL UNIQUE,
    gender ENUM('Male', 'Female', 'Others') NOT NULL,
    registration_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
desc driver;

select * from driver;
select * from users;
select * from admin;
select * from bookings;
create table admin(
aid int primary key auto_increment,
name varchar(100),
full_name VARCHAR(100) NOT NULL,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    contact_number VARCHAR(10) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    gender ENUM('Male', 'Female', 'Others') NOT NULL,
    registration_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
desc admin;

INSERT INTO admin (name, full_name, username, password, contact_number, email, gender) 
VALUES 
('Admin User', 'John Doe', 'admin_johndoe', 'securepassword123', '1234567890', 'johndoe@example.com', 'Male');


delete from bookings where booking_id = 10;

