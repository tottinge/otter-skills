"""Order operations and their boundary adapters."""

from dataclasses import dataclass


def _integer_at_least(value: int, minimum: int, label: str) -> None:
    if type(value) is not int or value < minimum:
        raise ValueError(f"invalid {label}")


@dataclass(frozen=True)
class ClientId:
    value: int

    def __post_init__(self):
        _integer_at_least(self.value, 1, "client ID")


@dataclass(frozen=True)
class OrderId:
    value: int

    def __post_init__(self):
        _integer_at_least(self.value, 1, "order ID")


@dataclass(frozen=True)
class Timestamp:
    value: int

    def __post_init__(self):
        _integer_at_least(self.value, 0, "timestamp")


@dataclass(frozen=True)
class Request:
    client_id: ClientId
    order_id: OrderId
    timestamp: Timestamp

    def __post_init__(self):
        if not isinstance(self.client_id, ClientId):
            raise TypeError("client_id must be ClientId")
        if not isinstance(self.order_id, OrderId):
            raise TypeError("order_id must be OrderId")
        if not isinstance(self.timestamp, Timestamp):
            raise TypeError("timestamp must be Timestamp")

    @classmethod
    def from_payload(cls, payload: dict) -> "Request":
        client_id = payload["client_id"]
        order_id = payload["order_id"]
        timestamp = payload["timestamp"]
        return cls(ClientId(client_id), OrderId(order_id), Timestamp(timestamp))


def check_status(request: Request) -> tuple:
    return "status", request.client_id.value, request.order_id.value, request.timestamp.value


def cancel_order(request: Request) -> tuple:
    return "cancel", request.client_id.value, request.order_id.value, request.timestamp.value


def lookup(payload: dict) -> tuple:
    return check_status(Request.from_payload(payload))


def cancel(payload: dict) -> tuple:
    return cancel_order(Request.from_payload(payload))
