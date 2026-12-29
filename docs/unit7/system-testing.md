
# Unit 7 – System Testing and Evaluation

## Project Information

- **Project:** IT Help Desk Ticket Management System
- **Author:** Shadi Abusharia
- **Course:** MSIT 5910 – Capstone Project
- **University:** University of the People
- **Testing Date:** December 23, 2026
- **Baseline Version:** v0.5.0
- **Platform:** Google AppSheet and Google Sheets

## 1. Testing Objectives

System testing evaluated the integrated application against its functional, security, reliability, and performance requirements.

The primary objectives were to:

- Verify mandatory field validation.
- Confirm successful ticket creation.
- Verify database synchronization and data persistence.
- Evaluate ticket search and retrieval.
- Review role-based access control.
- Validate ticket status transitions.
- Assess application performance.
- Identify unresolved defects and deployment limitations.

## 2. Testing Environment

| Component | Technology |
|---|---|
| Application interface | Google AppSheet |
| Database | Google Sheets |
| Authentication | Google account authentication |
| Authorization | Role-based access control |
| Reference logic testing | Python |
| Version control | Git and GitHub |
| Test data | Synthetic IT support requests |

## 3. Testing Methodology

The evaluation combined earlier integration testing, Python reference-model testing, automated performance measurements, database consistency checks, and live application validation.

The Unit 7 live system test examined the complete ticket submission workflow, including invalid submissions, corrected inputs, successful ticket creation, ticket retrieval, and database verification.

The Python reference model was tested separately and is not executed by the deployed AppSheet application.

## 4. Integration Testing Results

| Metric | Result |
|---|---:|
| Total integration test cases | 15 |
| Initially passed | 13 |
| Initially failed | 2 |
| Successfully corrected and retested | 1 |
| Final passed | 14 |
| Remaining failed | 1 |
| Initial pass rate | 86.67% |
| Final pass rate | 93.33% |

The integration testing baseline was documented in GitHub pre-release v0.5.0.

## 5. Unit 7 Live System Testing

The live test was conducted on December 23, 2026.

| Test ID | Test action | Observed result | Status |
|---|---|---|---|
| V1 | Submit an empty ticket form | Three required-field warnings appeared | PASS |
| V2 | Enter subject and retry | Two required-field warnings remained | PASS |
| V3 | Enter description and retry | Category warning remained | PASS |
| V4 | Select Printer category and save | Ticket saved and dashboard opened | PASS |
| V5 | Search ticket and verify Google Sheets | One matching database record found | PASS |

### Verified Ticket Information

| Field | Recorded value |
|---|---|
| Ticket ID | bb5adc9a |
| Subject | Unit 7 validation check |
| Category | Printer |
| Priority | Medium |
| Status | Open |

The database increased from 30 to 31 records following the successful submission.

Exactly one record matched the generated ticket identifier. All five evaluated ticket values agreed with the submitted information.

## 6. Database Consistency and Reliability

Five consecutive database reads were evaluated before the live ticket submission.

The observations confirmed:

- Consistent results across the selected audited fields.
- Thirty unique ticket identifiers.
- Required fields populated in the baseline records.
- Valid ticket status values.
- Meaningful resolution notes for both final-status records.
- Successful persistence of the newly created ticket.

These observations provide limited evidence of short-term data consistency. They do not establish long-term reliability, concurrent-user performance, or production scalability.

An additional observation identified 24 baseline records containing the literal placeholder "Blank" in the Resolution field.

Reporting logic should distinguish meaningful resolution notes from placeholder values.

## 7. Performance Evaluation

### Application Response Pilot

Five automated ticket creation response measurements were recorded during Unit 6.

| Trial | Response time (seconds) |
|---|---:|
| 1 | 2.120 |
| 2 | 2.115 |
| 3 | 2.104 |
| 4 | 2.103 |
| 5 | 2.099 |
| Mean | 2.1082 |

All five pilot measurements satisfied the three-second response threshold.

This pilot measured the interval from Save to ticket appearance rather than the complete user workflow.

### Comparative Workflow Performance

| Operation | Google Sheets median (s) | AppSheet median (s) | Target achieved |
|---|---:|---:|---|
| Ticket creation | 4.370 | 6.867 | No |
| Ticket retrieval | 0.106 | 0.604 | No |
| Status update | 1.118 | 10.067 | No |

Both workflows preserved 25 of 25 scored values.

Although AppSheet demonstrated structured data entry and ticket management capabilities, it did not outperform the spreadsheet baseline in the three measured workflows.

Further performance optimization is required.

## 8. Defect Management

### IT09 – Ticket Closure Validation

**Status:** Resolved and successfully retested.

The original defect allowed an administrator to close a ticket without recording a meaningful resolution.

Corrective actions included:

- Restricting invalid status transitions.
- Requiring meaningful resolution information.
- Rejecting placeholder resolution values.
- Repeating the affected integration test.

The retest passed.

### IT12 – Data Retention and Authorized Deletion

**Defect ID:** DEF-U6-002

**Status:** Open.

Backup recovery and employee deletion restrictions were verified in the earlier integration evaluation.

However, authorized deletion under an approved retention policy remains unverified.

The proposed RP-001 retention policy specifies 90 days after ticket closure, subject to approval.

Deletion should remain disabled until the policy is approved and the required authorization, deletion, and audit checks are completed.

## 9. Security Evaluation

Earlier integration testing examined:

- Authenticated application access.
- Employee record isolation.
- Administrator update permissions.
- Restricted employee operations.
- Direct-link access behavior.

The available evidence supports selected access-control behaviors.

Additional negative authorization tests are required before wider deployment. The existing evidence does not establish comprehensive security assurance.

## 10. Usability and Acceptance Testing

Independent user acceptance testing and System Usability Scale (SUS) evaluation were not completed because participants were unavailable.

Developer-led functional workflow checks were completed instead.

These observations demonstrate selected application behaviors but cannot establish independent user satisfaction or usability.

Future evaluation should include:

- Independent participant recruitment.
- Standardized task instructions.
- Task completion measurements.
- Error and assistance tracking.
- System Usability Scale evaluation.

## 11. Overall Evaluation

The system demonstrated:

- Successful ticket submission.
- Mandatory field validation.
- Ticket retrieval.
- Database synchronization.
- Data persistence.
- Selected role-based access controls.
- Corrected ticket closure validation.

The remaining limitations include:

- One unresolved integration test.
- Unsuccessful comparative speed targets.
- Limited reliability testing.
- Incomplete independent usability evaluation.
- Unverified authorized retention-based deletion.

## 12. Deployment Recommendation

A controlled pilot is recommended rather than unrestricted production deployment.

Before wider deployment, the following activities should be completed:

1. Resolve DEF-U6-002.
2. Approve and verify the retention policy.
3. Optimize ticket creation and update workflows.
4. Expand negative authorization testing.
5. Conduct independent user acceptance testing.
6. Perform recovery and extended reliability testing.
7. Repeat performance evaluation under documented conditions.

## 13. Supporting Documentation

- [Software Requirements Specification](../SRS.md)
- [Unit Test Results](../unit_test_results.md)
- [Unit 6 Evaluation](../unit6/README.md)
- [Integration Testing](../unit6/unit6-integration-testing.md)
- [Performance Evaluation](../unit6/unit6-performance-evaluation.md)
- [Deployment and Maintenance](../unit6/unit6-deployment-maintenance.md)
- [Unit 6 Evidence](../unit6/evidence/)
- [GitHub Pre-release v0.5.0](https://github.com/shadiabusharia/IT-Help-Desk-Ticket-Management-System/releases/tag/v0.5.0)

## 14. References

- Abusharia, S. (2026, December 22). [Unit 6 integration testing, performance evaluation and deployment readiness (Version 0.5.0)](https://github.com/shadiabusharia/IT-Help-Desk-Ticket-Management-System/releases/tag/v0.5.0). GitHub.

- Martyniuk, I. (2026, November 17). [What is system testing? Types, process & best practices](https://testfort.com/blog/what-is-system-testing-in-software-testing). TestFort.

- OWASP Foundation. (2021). [A01:2021 – Broken access control](https://owasp.org/Top10/2021/A01_2021-Broken_Access_Control/).

---

**Author:** Shadi Abusharia

**Project:** MSIT 5910 – Capstone Project

**Institution:** University of the People

**Documentation Status:** Unit 7 system testing results documented for the Unit 8 professional portfolio.
