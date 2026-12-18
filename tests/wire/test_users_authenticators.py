import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_users_authenticators_delete_all() -> None:
    """Test deleteAll endpoint with WireMock"""
    test_id = "users.authenticators.delete_all.0"
    client = get_client(test_id)
    client.users.authenticators.delete_all(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/users/id/authenticators", None, 1)


def test_users_authenticators_delete_all_throws_bad_request_error() -> None:
    """Test deleteAll endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.authenticators.delete_all.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.authenticators.delete_all(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/authenticators", None, 1)


def test_users_authenticators_delete_all_throws_unauthorized_error() -> None:
    """Test deleteAll endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.authenticators.delete_all.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.authenticators.delete_all(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/authenticators", None, 1)


def test_users_authenticators_delete_all_throws_forbidden_error() -> None:
    """Test deleteAll endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.authenticators.delete_all.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.authenticators.delete_all(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/authenticators", None, 1)


def test_users_authenticators_delete_all_throws_too_many_requests_error() -> None:
    """Test deleteAll endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.authenticators.delete_all.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.authenticators.delete_all(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/authenticators", None, 1)
