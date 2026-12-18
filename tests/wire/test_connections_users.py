import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_connections_users_delete_by_email() -> None:
    """Test deleteByEmail endpoint with WireMock"""
    test_id = "connections.users.delete_by_email.0"
    client = get_client(test_id)
    client.connections.users.delete_by_email(
        id="id",
        email="email",
    )
    verify_request_count(test_id, "DELETE", "/connections/id/users", {"email": "email"}, 1)


def test_connections_users_delete_by_email_throws_bad_request_error() -> None:
    """Test deleteByEmail endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.users.delete_by_email.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.users.delete_by_email(
            id="id",
            email="email",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/users", {"email": "email"}, 1)


def test_connections_users_delete_by_email_throws_unauthorized_error() -> None:
    """Test deleteByEmail endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.users.delete_by_email.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.users.delete_by_email(
            id="id",
            email="email",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/users", {"email": "email"}, 1)


def test_connections_users_delete_by_email_throws_forbidden_error() -> None:
    """Test deleteByEmail endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.users.delete_by_email.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.users.delete_by_email(
            id="id",
            email="email",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/users", {"email": "email"}, 1)


def test_connections_users_delete_by_email_throws_not_found_error() -> None:
    """Test deleteByEmail endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.users.delete_by_email.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.users.delete_by_email(
            id="id",
            email="email",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/users", {"email": "email"}, 1)


def test_connections_users_delete_by_email_throws_too_many_requests_error() -> None:
    """Test deleteByEmail endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "connections.users.delete_by_email.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.connections.users.delete_by_email(
            id="id",
            email="email",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/users", {"email": "email"}, 1)
