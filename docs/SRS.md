# System Requirements (Design Draft)

## Functional
FR1: Create ticket with mandatory fields and unique ID.
FR2: Authenticate employee and administrator roles.
FR3: Employee can read only own ticket records.
FR4: Administrator can set priority and update status.
FR5: Search and filter authorized records.
FR6: Record resolution note, actor and timestamp for changes.
FR7: Deny unauthorized direct-link and modified-ID access.
FR8: Backup and delete synthetic records according to policy.

## Non-functional (provisional; not tested)
NFR1: Three-second normal task response with 30 synthetic tickets.
NFR2: At least 95% correct critical tasks in the evaluation.
NFR3: SUS target at least 70.
NFR4: Updates persist and backups can be restored.
NFR5: Handle 100 synthetic tickets in a test.
NFR6: No unauthorized read or update; HTTPS and restricted exports.
