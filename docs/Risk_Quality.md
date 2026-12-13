# Risk and Quality Analysis

## Risk Register

| # | Risk | Likelihood | Impact | Mitigation |
|---|------|-----------|--------|------------|
| R1 | Short schedule: the work had to be completed in four days instead of the planned period | High | High | Build only the five minimum functions first and add the design after they work; keep a daily task list |
| R2 | Database password exposed on the public GitHub repository | Medium | High | The password is read from an environment variable and is never written in the code; app.py was checked before each push |
| R3 | Unauthorized person changes complaint status | Medium | High | Admin login with a hashed password; every admin page checks the session and redirects to login |
| R4 | Loss of work or a broken environment | Medium | Medium | Frequent commits and pushes to GitHub; requirements.txt and Schema.sql allow the setup to be rebuilt |

## Quality Checks Performed

**Check 1: Functional testing against requirements.** Twelve test cases (see Testing) were run and all passed.

| Requirement | Test cases |
|-------------|------------|
| FR1, FR2 Submit complaint with unique ID | TC1, TC2, TC3 |
| FR3 Complaint list | TC4 |
| FR4 Status update | TC12 |
| FR5 Search by ID | TC5, TC6, TC7, TC8 |
| FR6 Admin login | TC9, TC10, TC11 |

**Check 2: Input validation and security check.** The following were checked:
- Empty fields are rejected (TC3).
- Non-numeric and injection-style search input is rejected (TC7, TC8).
- SQL statements use parameters, not string joining.
- Admin pages cannot be opened without login (TC11).
- Passwords are stored as hashes, not plain text.
- No password is present in the source code.

## Known Limitations
- There is no limit on repeated failed login attempts.
- Only one administrator role exists.
- The application was tested with sample data only.