import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    CreateLogStreamHttpRequestBody,
    ForbiddenError,
    LogStreamHttpSink,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_logStreams_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "log_streams.list_.0"
    client = get_client(test_id)
    client.log_streams.list()
    verify_request_count(test_id, "GET", "/log-streams", None, 1)


def test_logStreams_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "log_streams.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.log_streams.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/log-streams", None, 1)


def test_logStreams_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "log_streams.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.log_streams.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/log-streams", None, 1)


def test_logStreams_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "log_streams.list_.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.log_streams.list()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/log-streams", None, 1)


def test_logStreams_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "log_streams.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.log_streams.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/log-streams", None, 1)


def test_logStreams_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "log_streams.create.0"
    client = get_client(test_id)
    client.log_streams.create(
        request=CreateLogStreamHttpRequestBody(
            type="http",
            sink=LogStreamHttpSink(
                http_endpoint="httpEndpoint",
            ),
        ),
    )
    verify_request_count(test_id, "POST", "/log-streams", None, 1)


def test_logStreams_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "log_streams.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.log_streams.create(
            request=CreateLogStreamHttpRequestBody(
                type="http",
                sink=LogStreamHttpSink(
                    http_endpoint="httpEndpoint",
                ),
            ),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/log-streams", None, 1)


def test_logStreams_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "log_streams.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.log_streams.create(
            request=CreateLogStreamHttpRequestBody(
                type="http",
                sink=LogStreamHttpSink(
                    http_endpoint="httpEndpoint",
                ),
            ),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/log-streams", None, 1)


def test_logStreams_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "log_streams.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.log_streams.create(
            request=CreateLogStreamHttpRequestBody(
                type="http",
                sink=LogStreamHttpSink(
                    http_endpoint="httpEndpoint",
                ),
            ),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/log-streams", None, 1)


def test_logStreams_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "log_streams.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.log_streams.create(
            request=CreateLogStreamHttpRequestBody(
                type="http",
                sink=LogStreamHttpSink(
                    http_endpoint="httpEndpoint",
                ),
            ),
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/log-streams", None, 1)


def test_logStreams_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "log_streams.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.log_streams.create(
            request=CreateLogStreamHttpRequestBody(
                type="http",
                sink=LogStreamHttpSink(
                    http_endpoint="httpEndpoint",
                ),
            ),
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/log-streams", None, 1)


def test_logStreams_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "log_streams.get.0"
    client = get_client(test_id)
    client.log_streams.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/log-streams/id", None, 1)


def test_logStreams_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "log_streams.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.log_streams.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/log-streams/id", None, 1)


def test_logStreams_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "log_streams.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.log_streams.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/log-streams/id", None, 1)


def test_logStreams_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "log_streams.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.log_streams.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/log-streams/id", None, 1)


def test_logStreams_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "log_streams.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.log_streams.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/log-streams/id", None, 1)


def test_logStreams_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "log_streams.delete.0"
    client = get_client(test_id)
    client.log_streams.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/log-streams/id", None, 1)


def test_logStreams_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "log_streams.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.log_streams.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/log-streams/id", None, 1)


def test_logStreams_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "log_streams.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.log_streams.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/log-streams/id", None, 1)


def test_logStreams_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "log_streams.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.log_streams.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/log-streams/id", None, 1)


def test_logStreams_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "log_streams.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.log_streams.delete(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/log-streams/id", None, 1)


def test_logStreams_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "log_streams.delete.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.log_streams.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/log-streams/id", None, 1)


def test_logStreams_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "log_streams.update.0"
    client = get_client(test_id)
    client.log_streams.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/log-streams/id", None, 1)


def test_logStreams_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "log_streams.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.log_streams.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/log-streams/id", None, 1)


def test_logStreams_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "log_streams.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.log_streams.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/log-streams/id", None, 1)


def test_logStreams_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "log_streams.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.log_streams.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/log-streams/id", None, 1)


def test_logStreams_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "log_streams.update.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.log_streams.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/log-streams/id", None, 1)
