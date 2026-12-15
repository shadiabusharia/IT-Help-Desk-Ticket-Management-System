
import pytest

from src.ticket_logic import (
    create_ticket,
    can_view_ticket,
    update_ticket
)


@pytest.fixture
def ticket():
    return create_ticket(
        "employee@example.com",
        "Network issue",
        "Cannot connect to Wi-Fi",
        "Network"
    )


def test_valid_ticket(ticket):
    assert ticket["Subject"] == "Network issue"
    assert ticket["Category"] == "Network"


def test_empty_email():
    with pytest.raises(ValueError):
        create_ticket("", "Issue", "Details", "Network")


def test_empty_subject():
    with pytest.raises(ValueError):
        create_ticket(
            "employee@example.com", "", "Details", "Network"
        )


def test_empty_description():
    with pytest.raises(ValueError):
        create_ticket(
            "employee@example.com", "Issue", "", "Network"
        )


@pytest.mark.parametrize(
    "category",
    ["Hardware", "Software", "Account",
     "Network", "Printer", "Other"]
)
def test_valid_categories(category):
    result = create_ticket(
        "employee@example.com",
        "Issue", "Details", category
    )
    assert result["Category"] == category


def test_invalid_category():
    with pytest.raises(ValueError):
        create_ticket(
            "employee@example.com",
            "Issue", "Details", "Medium"
        )


def test_unique_ticket_ids(ticket):
    another = create_ticket(
        "employee@example.com",
        "Issue", "Details", "Network"
    )
    assert ticket["TicketID"] != another["TicketID"]


def test_default_priority(ticket):
    assert ticket["Priority"] == "Medium"


def test_default_status(ticket):
    assert ticket["Status"] == "Open"


def test_creation_timestamp(ticket):
    assert ticket["CreatedAt"]


def test_employee_own_ticket(ticket):
    assert can_view_ticket(
        "employee@example.com", "User", ticket
    )


def test_employee_other_ticket(ticket):
    assert not can_view_ticket(
        "another@example.com", "User", ticket
    )


def test_admin_access(ticket):
    assert can_view_ticket(
        "admin@example.com", "Admin", ticket
    )


def test_anonymous_access(ticket):
    assert not can_view_ticket("", "User", ticket)


def test_unknown_role(ticket):
    assert not can_view_ticket(
        "employee@example.com", "Unknown", ticket
    )


def test_admin_priority_update(ticket):
    result = update_ticket(
        ticket, "admin@example.com",
        "Admin", "High", "Open"
    )
    assert result["Priority"] == "High"


def test_admin_status_update(ticket):
    result = update_ticket(
        ticket, "admin@example.com",
        "Admin", "High", "In Progress"
    )
    assert result["Status"] == "In Progress"


def test_employee_update_denied(ticket):
    with pytest.raises(PermissionError):
        update_ticket(
            ticket, "employee@example.com",
            "User", "High", "Closed"
        )


def test_anonymous_update_denied(ticket):
    with pytest.raises(PermissionError):
        update_ticket(
            ticket, "", "Admin", "High", "Closed"
        )


def test_invalid_status(ticket):
    with pytest.raises(ValueError):
        update_ticket(
            ticket, "admin@example.com",
            "Admin", "High", "Invalid"
        )


def test_invalid_priority(ticket):
    with pytest.raises(ValueError):
        update_ticket(
            ticket, "admin@example.com",
            "Admin", "Urgent", "Open"
        )


def test_ownership_preserved(ticket):
    result = update_ticket(
        ticket, "admin@example.com",
        "Admin", "High", "In Progress"
    )
    assert result["EmployeeEmail"] == ticket["EmployeeEmail"]


def test_ticket_id_preserved(ticket):
    result = update_ticket(
        ticket, "admin@example.com",
        "Admin", "High", "In Progress"
    )
    assert result["TicketID"] == ticket["TicketID"]


def test_update_timestamp(ticket):
    result = update_ticket(
        ticket, "admin@example.com",
        "Admin", "High", "In Progress"
    )
    assert result["UpdatedAt"] is not None


def test_update_actor(ticket):
    result = update_ticket(
        ticket, "admin@example.com",
        "Admin", "High", "In Progress"
    )
    assert result["UpdatedBy"] == "admin@example.com"


def test_original_ticket_unchanged(ticket):
    update_ticket(
        ticket, "admin@example.com",
        "Admin", "High", "In Progress"
    )
    assert ticket["Priority"] == "Medium"
    assert ticket["Status"] == "Open"
