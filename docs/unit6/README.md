# Unit 6 | IT Help Desk evaluation

MSIT 5910 · December 19, 2026 · AppSheet and Google Sheets

## Application response

Five automated creation tests measured the interval from issuing Save to observing the new subject on the dashboard. Times were 2.120, 2.115, 2.104, 2.103 and 2.099 seconds. All five outputs matched the expected inputs and met the three-second limit. Mean response was 2.1082 seconds. Synchronization was checked separately.

## Workflow comparison

Five simulated requests per workflow were created, located by subject and changed from Open to In Progress. The starting workflow alternated. See [paired observations](../../evidence/unit6/timings.csv).

| Median seconds | Sheets | AppSheet | Target reduction | Outcome |
|---|---:|---:|---:|---|
| Create | 4.370 | 6.867 | 20% | Missed |
| Retrieve | 0.106 | 0.604 | 25% | Missed |
| Change status | 1.118 | 10.067 | 20% | Missed |

Both workflows had 25 correct values out of 25 scored fields, meeting the 95% accuracy goal. The checks covered subject, description, category and priority at creation and status after editing.

The creation timer included navigation and entry. Sheets used individual pastes. AppSheet used form controls and dashboard confirmation. Browser overhead, different endpoints and screenshot capture during early trials limit comparisons. Sheets creation trial 2 was repeated after a capture timeout. These results describe one automated pilot. Human productivity remains unmeasured.

## Usability

Participants could not be recruited. No System Usability Scale questionnaire was administered and no SUS score is available. The eight-dimension evaluator checklist is separate from user feedback. Future work should involve representative employees and administrators.

## Deployment scope

This documentation milestone records a prototype evaluation. A GitHub release does not deploy the AppSheet application. The evaluation workbook contained no recorded integration matrix or deployment checklist results at review. Before production use, document role checks, persistence, licensing, backup restoration and rollback. Keep private account details and real tickets outside the repository.
