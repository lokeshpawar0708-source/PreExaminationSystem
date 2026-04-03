create database preexam

use preexam;

create table teachers(
    UID_no INT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    contactno VARCHAR(15),
    subject VARCHAR(100)
);

create table duty(
    tracher_uid INT,
    name VARCHAR(100),
    subject VARCHAR(100),
    exam_date DATE,
    hall_no INT
)
