import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    PostConnectionKeysRequestContent,
    RotateConnectionKeysRequestContent,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_connections_keys_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "connections.keys.get.0"
    client = get_client(test_id)
    client.connections.keys.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/connections/id/keys", None, 1)


def test_connections_keys_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.keys.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.keys.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/keys", None, 1)


def test_connections_keys_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.keys.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.keys.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/keys", None, 1)


def test_connections_keys_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.keys.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.keys.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/keys", None, 1)


def test_connections_keys_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.keys.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.keys.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/keys", None, 1)


def test_connections_keys_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "connections.keys.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.connections.keys.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/keys", None, 1)


def test_connections_keys_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "connections.keys.create.0"
    client = get_client(test_id)
    client.connections.keys.create(
        id="id",
        request=PostConnectionKeysRequestContent(),
    )
    verify_request_count(test_id, "POST", "/connections/id/keys", None, 1)


def test_connections_keys_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.keys.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.keys.create(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/keys", None, 1)


def test_connections_keys_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.keys.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.keys.create(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/keys", None, 1)


def test_connections_keys_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.keys.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.keys.create(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/keys", None, 1)


def test_connections_keys_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.keys.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.keys.create(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/keys", None, 1)


def test_connections_keys_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "connections.keys.create.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.connections.keys.create(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/keys", None, 1)


def test_connections_keys_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "connections.keys.create.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.connections.keys.create(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/keys", None, 1)


def test_connections_keys_rotate() -> None:
    """Test rotate endpoint with WireMock"""
    test_id = "connections.keys.rotate.0"
    client = get_client(test_id)
    client.connections.keys.rotate(
        id="id",
        request=RotateConnectionKeysRequestContent(),
    )
    verify_request_count(test_id, "POST", "/connections/id/keys/rotate", None, 1)


def test_connections_keys_rotate_throws_bad_request_error() -> None:
    """Test rotate endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.keys.rotate.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.keys.rotate(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/keys/rotate", None, 1)


def test_connections_keys_rotate_throws_unauthorized_error() -> None:
    """Test rotate endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.keys.rotate.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.keys.rotate(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/keys/rotate", None, 1)


def test_connections_keys_rotate_throws_forbidden_error() -> None:
    """Test rotate endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.keys.rotate.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.keys.rotate(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/keys/rotate", None, 1)


def test_connections_keys_rotate_throws_not_found_error() -> None:
    """Test rotate endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.keys.rotate.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.keys.rotate(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/keys/rotate", None, 1)


def test_connections_keys_rotate_throws_too_many_requests_error() -> None:
    """Test rotate endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "connections.keys.rotate.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.connections.keys.rotate(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/keys/rotate", None, 1)
