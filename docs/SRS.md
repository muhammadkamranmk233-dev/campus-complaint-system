# Mini SRS: Campus Complaint Management System

## 1. Problem
Students have no simple, central way to report problems with campus
facilities or to check progress. Complaints can be lost or delayed.

## 2. Users
- Student: submits complaints, views the list and searches by ID.
- Administrator: views complaints and updates their status.

## 3. Functional Requirements
- FR1: A student can submit a complaint with name or ID, category,
  subject and description.
- FR2: The system saves each complaint in a database with a unique ID.
- FR3: The system lists complaints with ID, category, date and status.
- FR4: The administrator can change the status to Pending,
  In Progress or Resolved.
- FR5: A user can search for a complaint by its unique ID.
- FR6: The administrator must log in before changing a status.

## 4. Non-Functional Requirements
- NFR1 (Usability): A student can submit a complaint from a single page.
- NFR2 (Performance): Pages load within 3 seconds on the test computer.
- NFR3 (Security): Only a logged-in administrator can update a status.

## 5. Categories
Classroom, Laboratory, Cleanliness, IT Facility