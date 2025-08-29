# tkinter-crud-mysql
This is a Python GUI-based CRUD application built using Tkinter and MySQL. It allows users to Add, Show, Update, and Delete records from a MySQL database through a simple and interactive interface.

📌 Overview

This is a Python GUI-based CRUD (Create, Read, Update, Delete) application built using Tkinter for the frontend and MySQL/MariaDB as the backend database.

It allows users to easily manage records in a database with simple button clicks and a clean interface.

🚀 Features

✔ Add new records to the database
✔ Show all records in the database
✔ Update existing records
✔ Delete records by ID
✔ Interactive GUI built with Tkinter
✔ Backend database powered by MySQL/MariaDB

📂 Project Structure
Tkinter-CRUD-App/
│── app.py        # Main Python file (Tkinter GUI + CRUD operations)
│── README.md     # Documentation

🗄️ Database Details

The project uses a database named crud with a table named user.

Table Structure:
CREATE TABLE user (
    id INT PRIMARY KEY,
    category VARCHAR(100),
    status VARCHAR(100)
);

Sample Data:
id	category	status
1	clothing	200
3	shoes	500
4	sandle	300
5	bag	290
6	chappal	333
7	watch	234
🔧 Installation & Setup

Clone the repository

git clone https://github.com/<your-username>/tkinter-crud-app.git
cd tkinter-crud-app


Install required dependencies

pip install pymysql


Setup the Database

Open MySQL/MariaDB shell:

mysql -u root -p


Create database and table:

CREATE DATABASE crud;
USE crud;

CREATE TABLE user (
    id INT PRIMARY KEY,
    category VARCHAR(100),
    status VARCHAR(100)
);


Run the Application

python app.py

🖼️ GUI Preview

Add Window → Insert new record

Show Records → Display all records in the database

Update Window → Update category and status by ID

Delete Window → Remove a record by ID

📚 Future Improvements

Add search functionality

Input validation for better error handling

Pagination for large datasets

Export records to CSV/Excel
