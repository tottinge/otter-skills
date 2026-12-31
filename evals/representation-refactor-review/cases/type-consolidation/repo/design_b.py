"""Order operations and their boundary adapters."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Request:
    client_id: int
    order_id: int
    timestamp: int


def check_status(request: Request) -> tuple:
    if type(request.client_id) is not int or request.client_id <= 0:
        raise ValueError("invalid client ID")
    if type(request.order_id) is not int or request.order_id <= 0:
        raise ValueError("invalid order ID")
    if type(request.timestamp) is not int or request.timestamp < 0:
        raise ValueError("invalid timestamp")
    return "status", request.client_id, request.order_id, request.timestamp


def cancel_order(request: Request) -> tuple:
    if type(request.client_id) is not int or request.client_id <= 0:
        raise ValueError("invalid client ID")
    if type(request.order_id) is not int or request.order_id <= 0:
        raise ValueError("invalid order ID")
    if type(request.timestamp) is not int or request.timestamp < 0:
        raise ValueError("invalid timestamp")
    return "cancel", request.client_id, request.order_id, request.timestamp


def lookup(payload: dict) -> tuple:
    return check_status(Request(payload["client_id"], payload["order_id"], payload["timestamp"]))


def cancel(payload: dict) -> tuple:
    return cancel_order(Request(payload["client_id"], payload["order_id"], payload["timestamp"]))
