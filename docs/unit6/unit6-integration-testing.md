# Unit 6 – Integration Testing Evaluation

## 1. Project Information

- Project: Web-Based IT Help Desk Ticket Management System
- Course: MSIT 5910 – Capstone Project
- Application platform: Google AppSheet
- Database: Google Sheets
- Testing environment: Simulated IT support requests
- Evaluation period: December 2026

## 2. Integration Testing Objectives

The integration testing evaluation examined the interaction between the application interface, authentication mechanisms, role-based permissions, ticket management functions, and Google Sheets database.

The evaluation also examined input validation, data persistence, synchronization, backup and restoration, and unauthorized access restrictions.

## 3. Integration Testing Results

| Evaluation Metric | Result |
|---|---:|
| Total integration tests | 15 |
| Tests executed | 15 |
| Tests not executed | 0 |
| Initial passes | 13 |
| Initial failures | 2 |
| Initial pass rate | 86.67% |
| Successful retests | 1 |
| Final passed tests | 14 |
| Final failed tests | 1 |
| Final pass rate | 93.33% |
| Test execution rate | 100% |

## 4. Defect Management

Two defects were identified during integration testing.

| Defect ID | Status |
|---|---|
| DEF-U6-001 | Resolved |
| DEF-U6-002 | Open |

DEF-U6-001 was resolved and successfully retested.

DEF-U6-002 remains open because the proposed data retention policy has not been approved and retention-based authorized deletion has not been implemented.

The outstanding defect affects requirements FR8 and NFR4.

The defect resolution rate was 50%.

## 5. Security and Access Control Validation

IT13 verified that employees could not access another employee's restricted ticket through direct application links or modified ticket identifiers.

IT14 verified that employees could not modify administrator-only ticket fields, including Status, Priority, and Resolution.

Database verification confirmed that protected field values remained unchanged during the unauthorized modification test.

These results demonstrate that the tested access restrictions operated as expected under the simulated scenarios.

## 6. Data Persistence and Synchronization

IT15 verified that authorized ticket changes remained consistent after application synchronization and reopening the application in a separate browser session.

Updated ticket values were verified against the Google Sheets database.

## 7. Supporting Evidence

Detailed test records and supporting screenshots are maintained in the Unit 6 System Performance Evaluation workbook and associated evidence collection.

Relevant worksheets include:

- Integration Tests
- Defect Log
- Retention Policy
- Summary

## 8. Testing Limitations

Testing was conducted using simulated IT support requests rather than a live organizational workload.

The evaluation does not establish security effectiveness under every possible attack scenario or reliability under concurrent production workloads.

Retention-based deletion remains outstanding.

## 9. Conclusion

All 15 planned integration tests were executed. Following corrective action and retesting, 14 tests passed, resulting in a final integration testing pass rate of 93.33%.

The prototype demonstrated satisfactory integration across most tested functions.

However, unrestricted production use is not recommended until outstanding retention requirements, performance limitations, and production authorization are addressed.
