# Unit 6 – System Performance Evaluation

## 1. Project Information

- Project: Web-Based IT Help Desk Ticket Management System
- Course: MSIT 5910 – Capstone Project
- Application platform: Google AppSheet
- Database: Google Sheets
- Evaluation period: December 2026
- Testing environment: Simulated IT support requests

## 2. Evaluation Objectives

The system performance evaluation examined application response latency, comparative workflow efficiency, field accuracy, task completion success, and usability characteristics.

The evaluation compared the AppSheet prototype with a conventional Google Sheets ticket management workflow using simulated support requests.

## 3. Application Response Latency

Application response latency was evaluated against requirement NFR1 using an automated browser-based pilot.

The measurement started when the Save button was clicked and ended when the saved ticket was first detected on the administrator dashboard.

Five ticket creation trials were conducted.

| Trial | Response Time (seconds) | Correct Output | Result |
|---|---:|---|---|
| 1 | 2.120 | Yes | Pass |
| 2 | 2.115 | Yes | Pass |
| 3 | 2.104 | Yes | Pass |
| 4 | 2.103 | Yes | Pass |
| 5 | 2.099 | Yes | Pass |

### Latency Summary

| Evaluation Metric | Result |
|---|---:|
| Average response time | 2.1082 seconds |
| Minimum response time | 2.099 seconds |
| Maximum response time | 2.120 seconds |
| Median response time | 2.104 seconds |
| Standard deviation | 0.0089 seconds |
| Total trials | 5 |
| Successful trials | 5 |
| Failed trials | 0 |
| Observed success rate | 100% |
| Acceptance threshold | 3 seconds |
| Target compliance rate | 95% |
| Observed threshold compliance | 100% |

Evaluation result: PASS for the tested ticket creation operation.

All five measured trials satisfied the three-second response threshold and produced correct outputs.

These results apply only to the tested operation and do not establish performance under concurrent production workloads.

## 4. Comparative Workflow Performance

The comparative evaluation examined three ticket management operations:

- Ticket creation
- Ticket retrieval
- Ticket status updates

Five trials were conducted for each operation in each workflow, producing 15 paired comparative trials.

Median task completion times were used for comparison.

| Operation | Google Sheets Median (s) | AppSheet Median (s) | Time Reduction | Target | Result |
|---|---:|---:|---:|---:|---|
| Ticket creation | 4.370 | 6.867 | -57.14% | 20% | Fail |
| Ticket retrieval | 0.106 | 0.604 | -469.81% | 25% | Fail |
| Status update | 1.118 | 10.067 | -800.45% | 20% | Fail |

Time reduction was calculated using:

Time Reduction (%) = ((Spreadsheet Time - AppSheet Time) / Spreadsheet Time) x 100

Negative values indicate that the AppSheet workflow required more time than the spreadsheet workflow.

### Comparative Performance Summary

| Evaluation Metric | Result |
|---|---|
| Comparative trials | 15 paired trials |
| Speed improvement targets achieved | 0 of 3 |
| Google Sheets task completion success | 100% |
| AppSheet task completion success | 100% |
| Overall comparative evaluation | Partial achievement |

The AppSheet prototype did not achieve the expected task completion time improvements.

Potential contributing factors include form interaction, application processing, synchronization, and measurement overhead. These factors require further investigation.

## 5. Field Accuracy Evaluation

Field accuracy was evaluated using ticket creation and status update operations.

The evaluated creation fields included Subject, Description, Category, and Priority.

Status was evaluated during ticket update operations.

| Evaluation Metric | Result |
|---|---:|
| Google Sheets field accuracy | 100% |
| AppSheet field accuracy | 100% |
| AppSheet accuracy target | 95% |

Evaluation result: PASS.

Both workflows achieved 100% observed field accuracy. The AppSheet prototype met the predefined accuracy target, but it did not demonstrate an accuracy improvement over the spreadsheet baseline.

## 6. Usability Evaluation

A developer-led usability inspection was conducted using simulated support requests and employee and administrator application roles.

| Usability Dimension | Assessment |
|---|---|
| Interface clarity | Good |
| Navigation | Good |
| Error prevention | Good |
| System feedback | Good |
| Consistency | Good |
| Role appropriateness | Good |
| Workflow efficiency | Needs Improvement |
| Error recovery | Good |

### Usability Summary

| Evaluation Metric | Result |
|---|---|
| Dimensions evaluated | 8 |
| Good assessments | 7 |
| Needs improvement | 1 |
| Poor assessments | 0 |
| Positive assessment rate | 87.50% |
| Independent participants | 0 |
| System Usability Scale | Not conducted |
| Overall evaluation | Partially satisfactory |

Independent participants were unavailable during the evaluation period. Consequently, the System Usability Scale assessment was not conducted.

The positive assessment rate represents developer-led inspection results and should not be interpreted as an independent user satisfaction score.

## 7. Performance Chart

A comparative column chart was created in the Unit 6 System Performance Evaluation workbook.

The chart compares median ticket creation, retrieval, and status update times between Google Sheets and AppSheet.

The chart demonstrates that Google Sheets required less task completion time for all three tested operations.

## 8. Recommended Improvements

The following improvements are recommended:

1. Optimize application form interactions.
2. Investigate synchronization delays.
3. Review unnecessary application processing.
4. Improve synchronization progress feedback.
5. Repeat comparative performance testing after optimization.
6. Conduct concurrent workload testing.
7. Recruit independent participants for future usability evaluation.
8. Resolve outstanding retention management requirements.

## 9. Supporting Evidence

Supporting results and screenshots are maintained in the Unit 6 System Performance Evaluation workbook.

Relevant worksheets include:

- Application Latency
- Comparative Performance
- Performance Chart
- Usability Evaluation
- Integration Tests
- Summary
- Deployment Checklist

## 10. Evaluation Limitations

The evaluation was conducted using simulated IT support requests rather than a live organizational workload.

The application latency evaluation consisted of five single-user pilot trials.

Comparative timing included measurement overhead, and the results should be interpreted as exploratory.

Independent user satisfaction was not measured.

Concurrent workload performance, long-term reliability, and unrestricted production readiness were not established.

## 11. Conclusion

The AppSheet prototype achieved an average ticket creation response latency of 2.1082 seconds, with all five measured trials satisfying the three-second threshold.

The application also achieved 100% observed field accuracy and task completion success during comparative testing.

However, none of the three comparative speed improvement targets were achieved.

The developer-led usability inspection produced seven good assessments across eight evaluated dimensions, with workflow efficiency requiring improvement.

The overall performance evaluation therefore represents partial achievement of the project objectives.

Further optimization, independent usability validation, outstanding defect resolution, and formal production authorization are required before unrestricted production use.
