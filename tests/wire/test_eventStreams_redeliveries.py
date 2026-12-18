import pytest
from .conftest import get_client, verify_request_count

from auth0.management import ConflictError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_eventStreams_redeliveries_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "event_streams.redeliveries.create.0"
    client = get_client(test_id)
    client.event_streams.redeliveries.create(
        id="id",
    )
    verify_request_count(test_id, "POST", "/event-streams/id/redeliver", None, 1)


def test_eventStreams_redeliveries_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "event_streams.redeliveries.create.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.event_streams.redeliveries.create(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/event-streams/id/redeliver", None, 1)


def test_eventStreams_redeliveries_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "event_streams.redeliveries.create.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.event_streams.redeliveries.create(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/event-streams/id/redeliver", None, 1)


def test_eventStreams_redeliveries_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "event_streams.redeliveries.create.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.event_streams.redeliveries.create(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/event-streams/id/redeliver", None, 1)


def test_eventStreams_redeliveries_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "event_streams.redeliveries.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.event_streams.redeliveries.create(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/event-streams/id/redeliver", None, 1)


def test_eventStreams_redeliveries_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "event_streams.redeliveries.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.event_streams.redeliveries.create(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/event-streams/id/redeliver", None, 1)


def test_eventStreams_redeliveries_create_by_id() -> None:
    """Test createById endpoint with WireMock"""
    test_id = "event_streams.redeliveries.create_by_id.0"
    client = get_client(test_id)
    client.event_streams.redeliveries.create_by_id(
        id="id",
        event_id="event_id",
    )
    verify_request_count(test_id, "POST", "/event-streams/id/redeliver/event_id", None, 1)


def test_eventStreams_redeliveries_create_by_id_throws_unauthorized_error() -> None:
    """Test createById endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "event_streams.redeliveries.create_by_id.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.event_streams.redeliveries.create_by_id(
            id="id",
            event_id="event_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/event-streams/id/redeliver/event_id", None, 1)


def test_eventStreams_redeliveries_create_by_id_throws_forbidden_error() -> None:
    """Test createById endpoint error response (ForbiddenError) with WireMock"""
    test_id = "event_streams.redeliveries.create_by_id.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.event_streams.redeliveries.create_by_id(
            id="id",
            event_id="event_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/event-streams/id/redeliver/event_id", None, 1)


def test_eventStreams_redeliveries_create_by_id_throws_not_found_error() -> None:
    """Test createById endpoint error response (NotFoundError) with WireMock"""
    test_id = "event_streams.redeliveries.create_by_id.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.event_streams.redeliveries.create_by_id(
            id="id",
            event_id="event_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/event-streams/id/redeliver/event_id", None, 1)


def test_eventStreams_redeliveries_create_by_id_throws_conflict_error() -> None:
    """Test createById endpoint error response (ConflictError) with WireMock"""
    test_id = "event_streams.redeliveries.create_by_id.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.event_streams.redeliveries.create_by_id(
            id="id",
            event_id="event_id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/event-streams/id/redeliver/event_id", None, 1)


def test_eventStreams_redeliveries_create_by_id_throws_too_many_requests_error() -> None:
    """Test createById endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "event_streams.redeliveries.create_by_id.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.event_streams.redeliveries.create_by_id(
            id="id",
            event_id="event_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/event-streams/id/redeliver/event_id", None, 1)
