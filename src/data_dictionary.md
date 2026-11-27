# Proposed Ticket Data Dictionary

| Field | Type | Notes |
|---|---|---|
| ticket_id | String | Unique, generated, nonsecret |
| owner_id | String | Identity mapped to authenticated employee |
| subject | String | Required |
| description | Text | Required, fictional for prototype |
| category | Enum | Printer, account, software, network, hardware |
| priority | Enum | Low, medium, high; administrator controlled |
| status | Enum | Open, In Progress, Resolved, Closed |
| created_at | DateTime | Assigned at creation |
| updated_at | DateTime | Updated at each change |
| resolution_note | Text | Administrator entry |

**Security:** Protect record operations by server-side identity and owner checks; UI filtering is insufficient.
