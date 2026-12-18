import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ForbiddenError,
    GoneError,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_events_subscribe() -> None:
    """Test subscribe endpoint with WireMock"""
    test_id = "events.subscribe.0"
    client = get_client(test_id)
    for _ in client.events.subscribe(
        from_="from",
        from_timestamp="from_timestamp",
        event_type=["connection.created"],
    ):
        pass
    verify_request_count(
        test_id,
        "GET",
        "/events",
        {"from": "from", "from_timestamp": "from_timestamp", "event_type": "connection.created"},
        1,
    )


def test_events_subscribe_throws_bad_request_error() -> None:
    """Test subscribe endpoint error response (BadRequestError) with WireMock"""
    test_id = "events.subscribe.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        for _ in client.events.subscribe():
            pass
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/events", None, 1)


def test_events_subscribe_throws_unauthorized_error() -> None:
    """Test subscribe endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "events.subscribe.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        for _ in client.events.subscribe():
            pass
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/events", None, 1)


def test_events_subscribe_throws_forbidden_error() -> None:
    """Test subscribe endpoint error response (ForbiddenError) with WireMock"""
    test_id = "events.subscribe.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        for _ in client.events.subscribe():
            pass
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/events", None, 1)


def test_events_subscribe_throws_not_found_error() -> None:
    """Test subscribe endpoint error response (NotFoundError) with WireMock"""
    test_id = "events.subscribe.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        for _ in client.events.subscribe():
            pass
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/events", None, 1)


def test_events_subscribe_throws_gone_error() -> None:
    """Test subscribe endpoint error response (GoneError) with WireMock"""
    test_id = "events.subscribe.5"
    client = get_client(test_id)
    with pytest.raises(GoneError) as exc_info:
        for _ in client.events.subscribe():
            pass
    assert exc_info.value.status_code == 410
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/events", None, 1)


def test_events_subscribe_throws_too_many_requests_error() -> None:
    """Test subscribe endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "events.subscribe.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        for _ in client.events.subscribe():
            pass
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/events", None, 1)
