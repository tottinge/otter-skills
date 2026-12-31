"""Order operations and their boundary adapters."""


def check_status(client_id: int, order_id: int, timestamp: int) -> tuple:
    if type(client_id) is not int or client_id <= 0:
        raise ValueError("invalid client ID")
    if type(order_id) is not int or order_id <= 0:
        raise ValueError("invalid order ID")
    if type(timestamp) is not int or timestamp < 0:
        raise ValueError("invalid timestamp")
    return "status", client_id, order_id, timestamp


def cancel_order(client_id: int, order_id: int, timestamp: int) -> tuple:
    if type(client_id) is not int or client_id <= 0:
        raise ValueError("invalid client ID")
    if type(order_id) is not int or order_id <= 0:
        raise ValueError("invalid order ID")
    if type(timestamp) is not int or timestamp < 0:
        raise ValueError("invalid timestamp")
    return "cancel", client_id, order_id, timestamp


def lookup(payload: dict) -> tuple:
    return check_status(payload["client_id"], payload["order_id"], payload["timestamp"])


def cancel(payload: dict) -> tuple:
    return cancel_order(payload["client_id"], payload["order_id"], payload["timestamp"])
