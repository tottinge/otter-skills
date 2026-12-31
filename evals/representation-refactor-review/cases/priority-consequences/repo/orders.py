"""In-memory order status query. This fixture has no external effects."""


STATUSES = {
    (11, 29): "awaiting dispatch",
    (29, 11): "delivered",
}


def check_status(client_id: int, order_id: int) -> str:
    if type(client_id) is not int or client_id <= 0:
        raise ValueError("invalid client ID")
    if type(order_id) is not int or order_id <= 0:
        raise ValueError("invalid order ID")
    return STATUSES[(client_id, order_id)]
