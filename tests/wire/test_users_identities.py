import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ConflictError, ForbiddenError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_users_identities_link() -> None:
    """Test link endpoint with WireMock"""
    test_id = "users.identities.link.0"
    client = get_client(test_id)
    client.users.identities.link(
        id="id",
    )
    verify_request_count(test_id, "POST", "/users/id/identities", None, 1)


def test_users_identities_link_throws_bad_request_error() -> None:
    """Test link endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.identities.link.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.identities.link(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/identities", None, 1)


def test_users_identities_link_throws_unauthorized_error() -> None:
    """Test link endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.identities.link.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.identities.link(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/identities", None, 1)


def test_users_identities_link_throws_forbidden_error() -> None:
    """Test link endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.identities.link.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.identities.link(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/identities", None, 1)


def test_users_identities_link_throws_conflict_error() -> None:
    """Test link endpoint error response (ConflictError) with WireMock"""
    test_id = "users.identities.link.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.users.identities.link(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/identities", None, 1)


def test_users_identities_link_throws_too_many_requests_error() -> None:
    """Test link endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.identities.link.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.identities.link(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/identities", None, 1)


def test_users_identities_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "users.identities.delete.0"
    client = get_client(test_id)
    client.users.identities.delete(
        id="id",
        provider="ad",
        user_id="user_id",
    )
    verify_request_count(test_id, "DELETE", "/users/id/identities/ad/user_id", None, 1)


def test_users_identities_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.identities.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.identities.delete(
            id="id",
            provider="ad",
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/identities/ad/user_id", None, 1)


def test_users_identities_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.identities.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.identities.delete(
            id="id",
            provider="ad",
            user_id="user_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/identities/ad/user_id", None, 1)


def test_users_identities_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.identities.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.identities.delete(
            id="id",
            provider="ad",
            user_id="user_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/identities/ad/user_id", None, 1)


def test_users_identities_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.identities.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.identities.delete(
            id="id",
            provider="ad",
            user_id="user_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/identities/ad/user_id", None, 1)
