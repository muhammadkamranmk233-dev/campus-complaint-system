# Design

## 1. Use Case Diagram
```mermaid
flowchart LR
    S[Student]
    A[Administrator]
    subgraph System[Campus Complaint Management System]
        U1([Submit complaint])
        U2([View complaint list])
        U3([Search by ID])
        U4([Log in])
        U5([Update status])
    end
    S --- U1
    S --- U2
    S --- U3
    A --- U2
    A --- U3
    A --- U4
    A --- U5
```

## 2. Activity Diagram
```mermaid
flowchart TD
    Start((Start)) --> Form[Student fills in form]
    Form --> Valid{All fields filled?}
    Valid -- No --> Form
    Valid -- Yes --> Save[Save with unique ID, status Pending]
    Save --> Login[Administrator logs in]
    Login --> Update[Update status: Pending, In Progress or Resolved]
    Update --> End((End))
```

## 3. ER Diagram
```mermaid
erDiagram
    ADMIN |o--o{ COMPLAINT : updates
    ADMIN {
        int admin_id PK
        string username
        string password_hash
    }
    COMPLAINT {
        int complaint_id PK
        string student_id
        string category
        string subject
        string description
        string status
        datetime created_at
        int updated_by FK
    }
```