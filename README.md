# Campus Complaint Management System

A web application where students submit campus complaints and track their status, and an administrator updates the status. Software Engineering mini project, Kohat University of Science and Technology.

**Author:** Muhammad Kamran (AI120252026)

## Features
- Submit a complaint with a unique ID
- View the complaint list
- Search a complaint by ID
- Admin login (hashed password)
- Admin status update: Pending, In Progress, Resolved

## Technology
Python, Flask, MySQL, HTML, Bootstrap

## Setup
1. Install Python 3 and MySQL Server.
2. Install packages:
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Create the database and tables:
   ```
   mysql -u root -p -e "source Schema.sql"
   ```
4. Create the database user (use your own password):
   ```sql
   CREATE USER 'campus_app'@'localhost' IDENTIFIED BY 'your-password';
   GRANT ALL PRIVILEGES ON campus_complaints_db.* TO 'campus_app'@'localhost';
   ```
5. Set the password and create an admin account:
   ```
   $env:DB_PASSWORD="your-password"
   python create_admin.py
   ```
6. Run the app:
   ```
   python app.py
   ```
7. Open http://127.0.0.1:5000

## Documentation
Requirements and design diagrams are in the `docs` folder.