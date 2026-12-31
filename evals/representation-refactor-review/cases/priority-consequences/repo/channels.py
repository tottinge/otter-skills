"""Current adapters for different input formats."""

from orders import check_status


def web_lookup(payload: dict) -> str:
    return check_status(payload["client_id"], payload["order_id"])


def mobile_lookup(payload: dict) -> str:
    return check_status(payload["client"], payload["order"])


def batch_lookup(row: tuple[int, int]) -> str:
    client_id, order_id = row
    return check_status(client_id, order_id)


def support_lookup(ticket: dict) -> str:
    return check_status(ticket["account"]["client_id"], ticket["order_id"])
