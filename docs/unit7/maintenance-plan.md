
# Unit 7 – Software Maintenance Plan

## Project Information

- **Project:** IT Help Desk Ticket Management System
- **Author:** Shadi Abusharia
- **Course:** MSIT 5910 – Capstone Project
- **University:** University of the People
- **Program:** Master of Science in Information Technology
- **Platform:** Google AppSheet and Google Sheets

## 1. Purpose

This maintenance plan establishes procedures for maintaining
the functionality, security, reliability, performance,
and sustainability of the IT Help Desk Ticket Management System.

The plan addresses identified system limitations and provides
a structured approach to supporting future improvements,
incident resolution, configuration changes, and controlled
deployment.

The system is recommended for a controlled pilot rather than
unrestricted production deployment.

## 2. Maintenance Objectives

- Maintain application availability and reliability.
- Protect ticket information and user privacy.
- Preserve database accuracy and consistency.
- Monitor application performance.
- Resolve identified defects.
- Maintain role-based access restrictions.
- Support backup and recovery procedures.
- Document configuration changes.
- Improve usability and workflow efficiency.

## 3. Maintenance Types

### 3.1 Corrective Maintenance

Corrective maintenance addresses identified defects and
unexpected application behavior.

Activities include:

- Investigating application errors.
- Correcting invalid workflow behavior.
- Resolving synchronization failures.
- Correcting data validation problems.
- Repeating affected integration tests.
- Recording defect resolution evidence.

The previously identified IT09 ticket closure validation
defect was corrected and successfully retested.

The IT12 retention and authorized deletion defect remains open.

### 3.2 Adaptive Maintenance

Adaptive maintenance ensures continued compatibility with
changes in the operating environment.

Activities include:

- Reviewing AppSheet platform updates.
- Monitoring Google Sheets compatibility.
- Reviewing authentication changes.
- Evaluating subscription and licensing requirements.
- Updating application configurations when necessary.
- Reviewing organizational and regulatory requirements.

Changes should be evaluated in a controlled environment
before being applied to the operational application.

### 3.3 Perfective Maintenance

Perfective maintenance improves existing functionality,
performance, and usability.

Activities include:

- Optimizing ticket creation workflows.
- Improving ticket retrieval efficiency.
- Reducing unnecessary status update steps.
- Improving dashboard navigation.
- Reviewing user feedback.
- Enhancing accessibility.
- Simplifying administrative workflows.

The comparative evaluation identified performance improvement
opportunities in ticket creation, retrieval, and status updates.

All three comparative speed targets remained unmet.

### 3.4 Preventive Maintenance

Preventive maintenance reduces the likelihood of future
system failures and security incidents.

Activities include:

- Reviewing access permissions.
- Monitoring synchronization errors.
- Verifying backup availability.
- Conducting regression testing.
- Reviewing database consistency.
- Maintaining technical documentation.
- Reviewing platform dependencies.
- Testing recovery procedures.

## 4. Maintenance Schedule

| Frequency | Maintenance activities |
|---|---|
| Daily | Review synchronization errors, application availability, and backup status |
| Weekly | Review incidents, unresolved defects, and regression test results |
| Monthly | Conduct performance testing with 30 trials per operation and review workflow efficiency |
| Quarterly | Review security controls, licensing, recovery procedures, and maintenance priorities |
| After significant changes | Conduct regression testing and update technical documentation |

These activities represent the proposed maintenance schedule
and should not be interpreted as completed maintenance work.

## 5. Maintenance Responsibilities

| Role | Responsibility |
|---|---|
| System administrator | Application configuration, access management, monitoring, and incident response |
| Maintenance owner | Defect prioritization, maintenance scheduling, and change approval |
| IT support personnel | Ticket workflow monitoring and operational issue reporting |
| Data owner | Retention policy approval and data governance |
| End users | Reporting application errors and usability concerns |

These roles represent proposed operational responsibilities
for future deployment.

## 6. Incident and Defect Management

The following process should be used to manage incidents:

1. Record the reported incident.
2. Identify affected functionality and users.
3. Assess severity and operational impact.
4. Assign a responsible maintenance owner.
5. Investigate the underlying cause.
6. Implement the correction in a controlled environment.
7. Perform functional and regression testing.
8. Record the observed results.
9. Approve the change before deployment.
10. Update technical documentation and close the incident.

### Defect Register

| Defect | Description | Status |
|---|---|---|
| IT09 | Ticket closure without meaningful resolution | Resolved |
| IT12 / DEF-U6-002 | Retention-based authorized deletion remains unverified | Open |

An unresolved defect must not be classified as resolved
until corrective action and successful retesting are documented.

## 7. Backup and Recovery Strategy

The maintenance strategy includes regular backup monitoring
and periodic recovery verification.

| Recovery metric | Proposed target |
|---|---|
| Recovery Time Objective (RTO) | 4 hours |
| Recovery Point Objective (RPO) | 24 hours |

The RTO represents the target duration for restoring service
following an interruption.

The RPO represents the maximum targeted period of potential
data loss following an incident.

These values are maintenance objectives rather than
guaranteed production service levels.

### Recovery Procedure

1. Identify the affected application or database component.
2. Restrict changes to affected records where appropriate.
3. Identify the most recent verified backup.
4. Restore the required data in a controlled environment.
5. Validate record identifiers and mandatory fields.
6. Verify application connectivity and synchronization.
7. Test essential ticket management workflows.
8. Document the recovery outcome.
9. Obtain authorization before resuming normal operations.

## 8. Data Retention and Disposal

### Proposed Retention Policy RP-001

The proposed policy establishes a retention period of
90 days after ticket closure, subject to formal approval.

The policy is intended to support responsible data management
while protecting ticket information from unauthorized deletion.

The following controls are required:

- Formal approval by the responsible data owner.
- Verification of ticket closure dates.
- Restriction of deletion permissions.
- Protection of records that are not eligible for disposal.
- Backup verification before authorized disposal.
- Documentation of disposal activities.
- Validation of applicable legal and organizational requirements.

### Current Limitation

Authorized retention-based deletion has not been fully verified.

Defect DEF-U6-002 therefore remains open.

Deletion should remain disabled until the policy is approved
and authorization, eligibility, disposal, and audit controls
have been successfully tested.

## 9. Security Maintenance

Security maintenance should include:

- Reviewing authenticated user access.
- Reviewing employee and administrator permissions.
- Removing unnecessary access privileges.
- Reviewing Google Sheets sharing permissions.
- Testing direct-link access restrictions.
- Reviewing application security filters.
- Investigating unauthorized access attempts.
- Protecting sensitive configuration information.
- Conducting negative authorization tests.

Security reviews should be repeated after significant
configuration changes.

## 10. Performance Monitoring

The Unit 6 performance pilot recorded a mean ticket creation
response time of 2.1082 seconds across five automated trials.

All five pilot measurements satisfied the three-second
response threshold.

However, the comparative workflow evaluation showed that
AppSheet was slower than the spreadsheet baseline.

| Operation | Google Sheets median (s) | AppSheet median (s) |
|---|---:|---:|
| Ticket creation | 4.370 | 6.867 |
| Ticket retrieval | 0.106 | 0.604 |
| Status update | 1.118 | 10.067 |

Monthly performance monitoring should include 30 trials
per evaluated operation under documented conditions.

Future measurements should record:

- Response time.
- Complete workflow duration.
- Successful task completion.
- Data accuracy.
- Synchronization behavior.
- Application errors.
- Observed performance limitations.

The response-time pilot and comparative workflow measurements
must remain separate because they measure different activities.

## 11. Regression Testing

Regression testing should be conducted after application
configuration changes, defect corrections, platform updates,
and workflow modifications.

The regression testing scope includes:

- User authentication.
- Role-based access restrictions.
- Mandatory field validation.
- Ticket creation.
- Ticket retrieval.
- Ticket assignment.
- Status transitions.
- Resolution validation.
- Database synchronization.
- Data consistency.
- Backup and recovery.
- Authorized retention-based disposal when approved.

Testing outcomes should be documented with expected results,
actual observations, pass or fail status, and supporting evidence.

## 12. Change and Configuration Management

Git and GitHub are used to maintain version-controlled
technical documentation, supporting Python reference logic,
test scripts, and project evidence.

AppSheet configuration changes must also be documented
because the deployed application configuration is not
automatically represented by the Python repository.

The proposed change management process includes:

1. Document the proposed change.
2. Assess the impact on requirements and security.
3. Obtain appropriate approval.
4. Create a development or feature branch when applicable.
5. Implement the change in a controlled environment.
6. Perform functional and regression testing.
7. Review the test results.
8. Update the supporting documentation.
9. Commit and merge approved repository changes.
10. Record the applicable release or configuration version.

## 13. Usability Improvement

Independent usability evaluation was not completed because
participants were unavailable during the academic project.

Future maintenance activities should include:

- Recruiting independent participants.
- Evaluating representative ticket workflows.
- Measuring task completion times.
- Recording user errors and assistance requirements.
- Collecting structured usability feedback.
- Conducting a System Usability Scale evaluation.
- Prioritizing improvements based on observed results.

No independent usability score is claimed.

## 14. Deployment Readiness

The system demonstrates selected functional capabilities
within a controlled academic evaluation environment.

The final integration pass rate was 93.33%, with 14 of
15 integration tests passing after corrective action.

Before unrestricted production deployment, the following
activities remain necessary:

- Resolve DEF-U6-002.
- Approve and verify retention policy RP-001.
- Improve comparative workflow performance.
- Conduct independent user acceptance testing.
- Expand security and reliability testing.
- Verify recovery objectives.
- Review licensing and operational requirements.

A controlled pilot remains the recommended deployment approach.

## 15. Supporting Documentation

- [Unit 7 Overview](README.md)
- [Unit 7 System Testing](system-testing.md)
- [Software Requirements Specification](../SRS.md)
- [Unit Testing Results](../unit_test_results.md)
- [Unit 6 Integration Testing](../unit6/unit6-integration-testing.md)
- [Unit 6 Performance Evaluation](../unit6/unit6-performance-evaluation.md)
- [Unit 6 Deployment and Maintenance](../unit6/unit6-deployment-maintenance.md)

## 16. Professional Portfolio

- [Published Professional Portfolio](https://shadiabusharia.github.io/IT-Help-Desk-Ticket-Management-System/)
- [GitHub Repository](https://github.com/shadiabusharia/IT-Help-Desk-Ticket-Management-System)

## 17. References

- Thales. (n.d.). [What is a software maintenance process? Four types of software maintenance](https://cpl.thalesgroup.com/software-monetization/four-types-of-software-maintenance).

- 5-Minute Lessons by Victor. (2024, June 28).
  [Types of software maintenance: Corrective, adaptive,
  perfective, and preventive](https://www.youtube.com/watch?v=_8aNZZaaoSQ).
  YouTube.

- Abusharia, S. (2026). Unit 7: System testing and software
  maintenance planning. MSIT 5910 Capstone Project,
  University of the People.

---

**Author:** Shadi Abusharia

**Institution:** University of the People

**Documentation Status:** Proposed maintenance plan documented
for the Unit 8 professional portfolio.
