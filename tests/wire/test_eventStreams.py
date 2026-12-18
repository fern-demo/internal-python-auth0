import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    CreateEventStreamWebHookRequestContent,
    EventStreamWebhookBasicAuth,
    EventStreamWebhookConfiguration,
    EventStreamWebhookDestination,
    ForbiddenError,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_eventStreams_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "event_streams.list_.0"
    client = get_client(test_id)
    client.event_streams.list(
        from_="from",
        take=1,
    )
    verify_request_count(test_id, "GET", "/event-streams", {"from": "from", "take": "1"}, 1)


def test_eventStreams_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "event_streams.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.event_streams.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/event-streams", None, 1)


def test_eventStreams_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "event_streams.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.event_streams.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/event-streams", None, 1)


def test_eventStreams_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "event_streams.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.event_streams.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/event-streams", None, 1)


def test_eventStreams_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "event_streams.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.event_streams.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/event-streams", None, 1)


def test_eventStreams_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "event_streams.create.0"
    client = get_client(test_id)
    client.event_streams.create(
        request=CreateEventStreamWebHookRequestContent(
            destination=EventStreamWebhookDestination(
                type="webhook",
                configuration=EventStreamWebhookConfiguration(
                    webhook_endpoint="webhook_endpoint",
                    webhook_authorization=EventStreamWebhookBasicAuth(
                        method="basic",
                        username="username",
                    ),
                ),
            ),
        ),
    )
    verify_request_count(test_id, "POST", "/event-streams", None, 1)


def test_eventStreams_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "event_streams.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.event_streams.create(
            request=CreateEventStreamWebHookRequestContent(
                destination=EventStreamWebhookDestination(
                    type="webhook",
                    configuration=EventStreamWebhookConfiguration(
                        webhook_endpoint="webhook_endpoint",
                        webhook_authorization=EventStreamWebhookBasicAuth(
                            method="basic",
                            username="username",
                        ),
                    ),
                ),
            ),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/event-streams", None, 1)


def test_eventStreams_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "event_streams.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.event_streams.create(
            request=CreateEventStreamWebHookRequestContent(
                destination=EventStreamWebhookDestination(
                    type="webhook",
                    configuration=EventStreamWebhookConfiguration(
                        webhook_endpoint="webhook_endpoint",
                        webhook_authorization=EventStreamWebhookBasicAuth(
                            method="basic",
                            username="username",
                        ),
                    ),
                ),
            ),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/event-streams", None, 1)


def test_eventStreams_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "event_streams.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.event_streams.create(
            request=CreateEventStreamWebHookRequestContent(
                destination=EventStreamWebhookDestination(
                    type="webhook",
                    configuration=EventStreamWebhookConfiguration(
                        webhook_endpoint="webhook_endpoint",
                        webhook_authorization=EventStreamWebhookBasicAuth(
                            method="basic",
                            username="username",
                        ),
                    ),
                ),
            ),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/event-streams", None, 1)


def test_eventStreams_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "event_streams.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.event_streams.create(
            request=CreateEventStreamWebHookRequestContent(
                destination=EventStreamWebhookDestination(
                    type="webhook",
                    configuration=EventStreamWebhookConfiguration(
                        webhook_endpoint="webhook_endpoint",
                        webhook_authorization=EventStreamWebhookBasicAuth(
                            method="basic",
                            username="username",
                        ),
                    ),
                ),
            ),
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/event-streams", None, 1)


def test_eventStreams_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "event_streams.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.event_streams.create(
            request=CreateEventStreamWebHookRequestContent(
                destination=EventStreamWebhookDestination(
                    type="webhook",
                    configuration=EventStreamWebhookConfiguration(
                        webhook_endpoint="webhook_endpoint",
                        webhook_authorization=EventStreamWebhookBasicAuth(
                            method="basic",
                            username="username",
                        ),
                    ),
                ),
            ),
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/event-streams", None, 1)


def test_eventStreams_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "event_streams.get.0"
    client = get_client(test_id)
    client.event_streams.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/event-streams/id", None, 1)


def test_eventStreams_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "event_streams.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.event_streams.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/event-streams/id", None, 1)


def test_eventStreams_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "event_streams.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.event_streams.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/event-streams/id", None, 1)


def test_eventStreams_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "event_streams.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.event_streams.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/event-streams/id", None, 1)


def test_eventStreams_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "event_streams.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.event_streams.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/event-streams/id", None, 1)


def test_eventStreams_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "event_streams.delete.0"
    client = get_client(test_id)
    client.event_streams.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/event-streams/id", None, 1)


def test_eventStreams_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "event_streams.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.event_streams.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/event-streams/id", None, 1)


def test_eventStreams_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "event_streams.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.event_streams.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/event-streams/id", None, 1)


def test_eventStreams_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "event_streams.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.event_streams.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/event-streams/id", None, 1)


def test_eventStreams_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "event_streams.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.event_streams.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/event-streams/id", None, 1)


def test_eventStreams_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "event_streams.update.0"
    client = get_client(test_id)
    client.event_streams.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/event-streams/id", None, 1)


def test_eventStreams_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "event_streams.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.event_streams.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/event-streams/id", None, 1)


def test_eventStreams_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "event_streams.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.event_streams.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/event-streams/id", None, 1)


def test_eventStreams_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "event_streams.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.event_streams.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/event-streams/id", None, 1)


def test_eventStreams_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "event_streams.update.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.event_streams.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/event-streams/id", None, 1)


def test_eventStreams_test() -> None:
    """Test test endpoint with WireMock"""
    test_id = "event_streams.test.0"
    client = get_client(test_id)
    client.event_streams.test(
        id="id",
        event_type="connection.created",
    )
    verify_request_count(test_id, "POST", "/event-streams/id/test", None, 1)


def test_eventStreams_test_throws_unauthorized_error() -> None:
    """Test test endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "event_streams.test.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.event_streams.test(
            id="id",
            event_type="connection.created",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/event-streams/id/test", None, 1)


def test_eventStreams_test_throws_forbidden_error() -> None:
    """Test test endpoint error response (ForbiddenError) with WireMock"""
    test_id = "event_streams.test.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.event_streams.test(
            id="id",
            event_type="connection.created",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/event-streams/id/test", None, 1)


def test_eventStreams_test_throws_too_many_requests_error() -> None:
    """Test test endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "event_streams.test.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.event_streams.test(
            id="id",
            event_type="connection.created",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/event-streams/id/test", None, 1)
