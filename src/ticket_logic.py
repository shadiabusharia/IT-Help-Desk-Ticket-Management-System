
from datetime import datetime, timezone
from uuid import uuid4

CATEGORIES = {
    "Hardware", "Software", "Account",
    "Network", "Printer", "Other"
}

PRIORITIES = {"Low", "Medium", "High", "Critical"}

STATUSES = {
    "Open", "In Progress", "Resolved", "Closed"
}


def create_ticket(email, subject, description, category):
    if not email.strip():
        raise ValueError("Employee email is required")

    if not subject.strip():
        raise ValueError("Subject is required")

    if not description.strip():
        raise ValueError("Description is required")

    if category not in CATEGORIES:
        raise ValueError("Invalid category")

    return {
        "TicketID": uuid4().hex,
        "EmployeeEmail": email.strip().lower(),
        "Subject": subject.strip(),
        "Description": description.strip(),
        "Category": category,
        "Priority": "Medium",
        "Status": "Open",
        "CreatedAt": datetime.now(timezone.utc).isoformat(),
        "Resolution": "",
        "UpdatedAt": None,
        "UpdatedBy": None
    }


def can_view_ticket(email, role, ticket):
    if not email or not email.strip():
        return False

    return (
        role == "Admin"
        or (
            role == "User"
            and email.strip().lower()
            == ticket["EmployeeEmail"]
        )
    )


def update_ticket(ticket, email, role, priority, status):
    if not email or not email.strip() or role != "Admin":
        raise PermissionError("Administrator access required")

    if priority not in PRIORITIES:
        raise ValueError("Invalid priority")

    if status not in STATUSES:
        raise ValueError("Invalid status")

    updated = ticket.copy()
    updated["Priority"] = priority
    updated["Status"] = status
    updated["UpdatedAt"] = datetime.now(
        timezone.utc
    ).isoformat()
    updated["UpdatedBy"] = email.strip().lower()

    return updated
