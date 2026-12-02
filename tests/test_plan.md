
# IT Help Desk Ticket Management System
## Requirements Verification and Test Plan

Status: Planned — Not Yet Executed

## Functional Requirements Tests

### TC01 — Valid Ticket Creation (FR1)
Submit a ticket with all mandatory fields.
Expected: Ticket saved with unique ID and timestamp.

### TC02 — Invalid Ticket Creation (FR1)
Submit a ticket with a missing subject.
Expected: Submission rejected with validation message.

### TC03 — Authorized Ticket Access (FR3)
Employee A opens their own ticket.
Expected: Access permitted.

### TC04 — Unauthorized Ticket Access (FR3, FR7)
Employee A attempts to access Employee B's ticket.
Expected: Access denied without data disclosure.

### TC05 — Priority Update (FR4)
Administrator changes ticket priority.
Expected: New priority saved and change recorded.

### TC06 — Unauthorized Update (FR4)
Employee attempts an administrator-only update.
Expected: Update denied.

### TC07 — Search and Filtering (FR5)
Search for unresolved high-priority tickets.
Expected: Correct authorized records returned.

### TC08 — Backup and Restoration (FR8)
Back up and restore synthetic ticket records.
Expected: Restored records match original records.

### TC09 — Authentication and Roles (FR2)
Test valid, invalid, and unauthenticated sessions.
Expected: Valid users receive appropriate roles;
invalid and unauthenticated users are denied.

### TC10 — Status Transition (FR4)
Administrator performs valid and invalid status changes.
Expected: Valid transitions saved; invalid ones rejected.

### TC11 — Resolution and Audit History (FR6)
Administrator records a ticket resolution.
Expected: Resolution, actor, timestamp, and
significant changes are recorded accurately.

### TC12 — Direct-Link Security (FR7)
Attempt unauthorized access using direct links
and modified ticket identifiers.
Expected: Access denied without data disclosure.

### TC13 — Controlled Data Deletion (FR8)
Perform authorized deletion of synthetic records.
Expected: Deletion follows the retention policy;
unauthorized deletion is denied.

## Non-Functional Requirements Verification

### NFR1 — Performance
Measure repeated ticket creation, retrieval,
and update operations under documented conditions.
Expected: At least 95% complete within three seconds.

### NFR2 — Accuracy
Calculate correct outcomes divided by attempted
critical task scenarios, multiplied by 100.
Expected: At least 95% correct outcomes.
All critical security tests must pass.

### NFR3 — Usability
Conduct six standardized tasks and administer
the System Usability Scale where participants
are available and participation is permitted.
Expected: SUS score of at least 70.

### NFR4 — Reliability
Verify data persistence and backup restoration.
Expected: Stored and restored records remain accurate.

### NFR5 — Scalability
Compare performance with 30 and 100 synthetic tickets.
Expected: Core functions remain operational without
architectural changes. Record response-time differences.

### NFR6 — Security
Verify HTTPS, authentication, record-level access,
restricted exports, and unauthorized access prevention.
Expected: No unauthorized read or update succeeds.

## Test Execution Records

For each test, record:
- Test case identifier
- Requirement identifier
- Execution date
- Expected result
- Actual result
- Pass or fail
- Supporting evidence
- Corrective action, if required

## Current Status

All 13 functional test cases and six non-functional
verification procedures are planned.

No test execution or successful results are claimed
at the current design stage.
