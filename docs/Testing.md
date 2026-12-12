# Test Cases

| ID | Feature | Input / Action | Expected Result | Actual Result | Status |
|----|---------|----------------|-----------------|---------------|--------|
| TC1 | Submit complaint | Fill all fields, click Submit | Complaint saved, unique ID shown | "Complaint submitted. Your complaint ID is 1." | Pass |
| TC2 | Submit complaint | Submit a second complaint | New, different ID shown | ID 2 was shown | Pass |
| TC3 | Submit complaint | Leave a field empty | Browser asks to fill the field | "Please fill in this field" | Pass |
| TC4 | View list | Open View Complaints | All complaints with ID, category, date, status | List showed ID, category, date and status | Pass |
| TC5 | Search | Search ID 1 | Complaint details shown | Details of complaint #1 shown | Pass |
| TC6 | Search | Search ID 999 | "No complaint found" message | "No complaint found with this ID." | Pass |
| TC7 | Search | Search "abc" | "Please enter a valid numeric ID" | "Please enter a valid numeric ID." | Pass |
| TC8 | Search | Search "1 OR 1=1" | Invalid ID message, no data shown | "Please enter a valid numeric ID." | Pass |
| TC9 | Admin login | Wrong password | "Wrong username or password" | "Wrong username or password." | Pass |
| TC10 | Admin login | Correct username and password | Dashboard opens | Dashboard opened | Pass |
| TC11 | Access control | Log out, open /admin directly | Redirected to login page | Redirected to login page | Pass |
| TC12 | Status update | Change a status, click Update | New status shown in dashboard and list | Status changed in dashboard and list | Pass |