# Unit 6 – Deployment and Maintenance Documentation

## 1. Project Information

| Field | Details |
|---|---|
| Project | Web-Based IT Help Desk Ticket Management System |
| Application | IT HelpDesk Ticket MGMT SYS |
| Course | MSIT 5910 – Capstone Project |
| Institution | University of the People |
| Application Platform | Google AppSheet |
| Database | Google Sheets |
| Version Control | GitHub |
| Evaluation Stage | Unit 6 – Integration, Evaluation, and Deployment |

## 2. Deployment Overview

The IT Help Desk Ticket Management System was developed using Google AppSheet with Google Sheets as the backend database.

The application supports employee ticket submission, ticket retrieval, administrator ticket management, status updates, input validation, and role-based access restrictions.

Deployment preparation included verification of application configuration, database connectivity, authentication, access restrictions, licensing, synchronization, and operational maintenance requirements.

The application is currently in the AppSheet deployed state. However, technical deployment status does not constitute formal production authorization.

## 3. Application Environment Configuration

The application environment was evaluated to verify that the principal configuration components were appropriately established.

| Configuration Component | Configuration / Verification |
|---|---|
| Application platform | Google AppSheet |
| Backend database | Google Sheets |
| Primary ticket table | Tickets |
| Primary key | TicketID |
| Authentication | User sign-in required |
| Application roles | Employee and Administrator |
| Access restrictions | Role-based security filters |
| Table permissions | Role-dependent update permissions |
| Input validation | Required fields and configured validation rules |
| Data synchronization | AppSheet and Google Sheets synchronization |
| Data persistence | Verified through integration testing |
| Version control | GitHub repository |

Environment configuration evidence is maintained in the Environment Configuration worksheet of the Unit 6 System Performance Evaluation workbook.

The tested configuration supported the evaluated ticket management operations and access control scenarios.

## 4. Application Licensing

The application licensing review identified AppSheet Core as the relevant subscription plan.

| Licensing Component | Details |
|---|---|
| Subscription plan | AppSheet Core |
| Documented price | USD 10 per user per month |
| Licensing evidence | U6_C01_Subscription_Licensing |
| Production licensing | Confirm entitlement and authorized user coverage before production use |

The documented subscription price reflects the licensing information recorded during the evaluation.

Actual organizational licensing costs depend on the number of authorized users, existing Google Workspace entitlements, and applicable subscription terms.

## 5. AppSheet Deployment Status

The application deployment status was reviewed through:

Manage > Deploy

The AppSheet editor confirmed that the IT HelpDesk Ticket MGMT SYS application was deployed.

| Deployment Component | Status |
|---|---|
| Application deployment state | Deployed |
| Environment configuration review | Completed |
| Licensing review | Completed |
| Fresh deployment diagnostic check | Not independently executed |
| Production authorization | Not granted |
| Unrestricted production readiness | Not achieved |

The deployment state was documented through screenshot evidence.

A fresh deployment diagnostic check was not independently executed during this evaluation.

Consequently, deployment verification was classified as partially satisfied in the Deployment Checklist.

## 6. Deployment Readiness Assessment

Deployment readiness was evaluated against 18 requirements.

The following table summarizes the checklist status recorded before completion of Unit 6 release management.

| Evaluation Metric | Result |
|---|---:|
| Total deployment requirements | 18 |
| Passed requirements | 12 |
| Failed requirements | 2 |
| Partially satisfied requirements | 3 |
| Pending requirements | 1 |
| Pass rate | 66.67% |
| Assessment completion rate | 94.44% |

These figures represent an interim assessment. The Deployment Checklist workbook remains the authoritative source for the latest status.

### 6.1 Failed Deployment Requirements

| Requirement ID | Requirement | Reason |
|---|---|---|
| DC08 | Data retention policy | Policy approval and authorized retention-based deletion remain outstanding |
| DC10 | Comparative workflow efficiency | None of the three comparative speed improvement targets were achieved |

### 6.2 Partially Satisfied Requirements

| Requirement ID | Requirement | Reason |
|---|---|---|
| DC12 | Usability evaluation | Developer-led inspection completed; independent participant validation outstanding |
| DC15 | AppSheet deployment check | Deployed state verified; fresh diagnostic check not independently executed |
| DC17 | Version control and release | Documentation in progress; final merging, tagging, and release management outstanding |

### 6.3 Pending Requirement

| Requirement ID | Requirement | Reason |
|---|---|---|
| DC18 | Production authorization | Outstanding risks have not been resolved or formally accepted |

## 7. Monitoring and Maintenance Strategy

The maintenance strategy combines preventive maintenance, corrective maintenance, operational monitoring, and periodic security reviews.

The purpose of the strategy is to maintain application availability, database integrity, access control effectiveness, and operational reliability.

### 7.1 Scheduled Maintenance Activities

| Maintenance Activity | Frequency | Responsible Role | Procedure | Expected Outcome |
|---|---|---|---|---|
| Application availability | Daily | Administrator | Open the application and verify authorized access | Application remains accessible |
| Synchronization monitoring | Daily | Administrator | Review synchronization errors and verify saved records | Consistent application and database records |
| Audit history review | Weekly | Administrator | Review available application activity and errors | Operational issues are identified |
| Database backup | Weekly | Administrator | Create a protected copy of the Google Sheets database | Recoverable backup available |
| Backup restoration test | Monthly | Administrator | Test restoration using a separate backup copy | Recovery capability verified |
| User access review | Monthly | Administrator | Review authorized users, roles, and security filters | Unauthorized access prevented |
| Performance monitoring | Weekly | Administrator | Repeat latency and comparative performance measurements | Performance degradation identified |
| Defect management | Weekly | Project Developer | Review open defects and document corrective actions | Outstanding defects tracked |
| Retention policy review | Monthly | Administrator | Review policy approval and controlled deletion implementation | Retention requirements addressed |
| Application updates | As required | Project Developer | Test changes before release and document versions in GitHub | Controlled application updates |
| Incident response | As required | Administrator | Record incidents, investigate causes, and restore service | Operational incidents managed |
| Usability review | After major updates | Project Developer | Repeat usability inspection and seek independent feedback when available | Usability issues identified |

The maintenance schedule defines proposed recurring operational activities.

Documentation of these procedures does not establish that all recurring maintenance activities have already been performed.

## 8. Application Monitoring

Application monitoring should include the following activities:

- Verify application availability.
- Review synchronization failures.
- Review available audit history.
- Investigate application errors.
- Verify database consistency.
- Monitor ticket submission and retrieval performance.
- Review unauthorized access attempts where monitoring information is available.
- Record identified defects and corrective actions.

The AppSheet monitoring and audit history interfaces provide operational information that can support troubleshooting and maintenance.

Monitoring evidence is maintained in the Unit 6 evidence collection.

## 9. Backup and Recovery Procedures

The Google Sheets backend requires protected backups to reduce the risk of accidental data loss.

The proposed backup procedure consists of the following steps:

1. Access the authorized Google Sheets database.
2. Create a protected backup copy.
3. Assign a date-based backup filename.
4. Restrict access to authorized personnel.
5. Verify that the required worksheets and records are included.
6. Record the backup date and responsible administrator.
7. Periodically test restoration using a separate environment or backup copy.

Backup restoration testing should avoid overwriting the active database.

Integration test IT12 documented backup and restoration verification during the evaluation.

Recurring backup execution and production recovery objectives require further operational validation.

## 10. Security Maintenance

Security maintenance should include:

- Reviewing authorized application users.
- Removing access for users who no longer require authorization.
- Reviewing employee and administrator permissions.
- Verifying security filters.
- Reviewing protected ticket fields.
- Reviewing available audit history.
- Retesting unauthorized access restrictions following configuration changes.
- Protecting database backups and sensitive evidence.

Integration tests IT13 and IT14 demonstrated that the tested unauthorized access and modification restrictions operated as expected.

These results apply to the evaluated scenarios and do not establish protection against every possible security threat.

## 11. Data Retention Management

The proposed data retention policy remains subject to approval.

Defect DEF-U6-002 remains open because retention-based authorized deletion has not been implemented.

| Retention Component | Status |
|---|---|
| Proposed retention policy | Documented |
| Policy approval | Pending |
| Retention-based deletion | Not implemented |
| Associated defect | DEF-U6-002 |
| Affected requirements | FR8 and NFR4 |

The retention policy should be formally approved before implementation of automated or scheduled deletion.

Deletion procedures should include appropriate authorization, backup considerations, and verification that eligible records are handled according to the approved policy.

The outstanding retention defect prevents full deployment readiness.

## 12. Performance Maintenance

Application response latency testing produced an average response time of 2.1082 seconds across five pilot trials.

All five trials satisfied the three-second response threshold for the tested operation.

However, comparative workflow testing demonstrated that the AppSheet workflow required longer median task completion times than Google Sheets for all three evaluated operations.

| Operation | Google Sheets Median | AppSheet Median |
|---|---:|---:|
| Ticket creation | 4.370 seconds | 6.867 seconds |
| Ticket retrieval | 0.106 seconds | 0.604 seconds |
| Status update | 1.118 seconds | 10.067 seconds |

None of the three comparative speed improvement targets were achieved.

Both workflows achieved 100% observed task completion success and 100% field accuracy for the evaluated tasks.

Recommended performance improvements include:

- Reviewing form interaction requirements.
- Investigating synchronization delays.
- Reviewing unnecessary application processing.
- Evaluating opportunities to simplify ticket update workflows.
- Repeating comparative measurements using consistent timing procedures.
- Evaluating performance with representative workloads and independent users when available.

Performance findings are exploratory because the evaluation used simulated requests and a single evaluator.

## 13. Incident Response and Defect Management

Operational incidents should be recorded and investigated using a structured process.

The proposed incident response procedure includes:

1. Identify and document the incident.
2. Determine the affected application components.
3. Assess operational and security impacts.
4. Apply appropriate containment or corrective measures.
5. Verify that the application and database operate correctly.
6. Record the resolution and supporting evidence.
7. Review preventive improvements.

The Unit 6 integration evaluation identified two defects.

| Defect ID | Status |
|---|---|
| DEF-U6-001 | Resolved and successfully retested |
| DEF-U6-002 | Open |

The defect resolution rate was 50%.

Outstanding defects should remain documented until corrective actions have been implemented and successfully verified.

## 14. Change Management and Version Control

GitHub is used to maintain project documentation, supporting source files, test records, and release history.

The proposed change management workflow includes:

1. Create a feature branch.
2. Implement or document the required changes.
3. Review the changes and supporting evidence.
4. Commit changes with descriptive commit messages.
5. Create a pull request.
6. Merge approved changes into the appropriate target branch.
7. Create a version tag.
8. Document the release and known limitations.
9. Update the Deployment Checklist.

GitHub version control supports traceability of repository changes.

AppSheet configuration changes require separate verification because the GitHub repository does not automatically version the complete hosted AppSheet application.

## 15. Outstanding Risks and Limitations

| Risk or Limitation | Current Status | Recommended Action |
|---|---|---|
| Retention policy approval | Pending | Obtain formal approval |
| Retention-based deletion | Not implemented | Implement and retest authorized deletion |
| Comparative workflow efficiency | Targets not achieved | Optimize workflows and repeat testing |
| Independent usability validation | Not conducted | Recruit independent participants when available |
| System Usability Scale | Not conducted | Conduct future participant-based evaluation |
| Fresh deployment diagnostic | Not independently executed | Complete and document a fresh diagnostic review |
| Concurrent production workloads | Not evaluated | Conduct representative workload testing |
| Recurring maintenance execution | Not yet verified | Establish operational maintenance records |
| Production authorization | Not granted | Obtain formal authorization after risk review |

## 16. Supporting Evidence

Deployment and maintenance documentation is supported by the following evaluation worksheets:

- Deployment Checklist
- Environment Configuration
- Monitoring and Maintenance
- Integration Tests
- Defect Log
- Retention Policy
- Application Latency
- Comparative Performance
- Usability Evaluation

Relevant screenshot evidence identifiers include:

| Evidence ID | Description |
|---|---|
| U6_C01 | Subscription and licensing |
| U6_C02 | Database configuration |
| U6_C03 | Authentication configuration |
| U6_C04 | Security configuration |
| U6_C05 | Synchronization configuration |
| U6_C06 | Environment configuration |
| U6_C07 | AppSheet deployment status |
| U6_C08 | Application monitoring |
| U6_C09 | Audit history |
| U6_C10 | Monitoring and maintenance plan |

Evidence should be reviewed for sensitive information before inclusion in the public GitHub repository.

## 17. Production Readiness Conclusion

The IT Help Desk Ticket Management System demonstrated functional capability, database connectivity, role-based access restrictions, input validation, and data persistence under the evaluated scenarios.

The application was confirmed to be in the AppSheet deployed state, and monitoring and maintenance procedures were documented.

Nevertheless, the system is not ready for unrestricted production use.

Production readiness remains conditional on resolution or formal acceptance of outstanding risks, including retention management, comparative performance limitations, independent usability validation, and deployment verification.

Formal production authorization has not been granted.

The current application should therefore be treated as an evaluated capstone prototype with documented operational limitations.

## 18. References

- Google AppSheet Help: https://support.google.com/appsheet/
- Google AppSheet Pricing: https://about.appsheet.com/pricing/
- GitHub Documentation: https://docs.github.com/
- Unit 6 System Performance Evaluation workbook.
- Unit 6 Integration Testing Documentation.
- Unit 6 Performance Evaluation Documentation.
