import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_users_refreshToken_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "users.refresh_token.list_.0"
    client = get_client(test_id)
    client.users.refresh_token.list(
        user_id="user_id",
        include_totals=True,
        from_="from",
        take=1,
    )
    verify_request_count(
        test_id, "GET", "/users/user_id/refresh-tokens", {"include_totals": "true", "from": "from", "take": "1"}, 1
    )


def test_users_refreshToken_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.refresh_token.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.refresh_token.list(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/user_id/refresh-tokens", None, 1)


def test_users_refreshToken_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.refresh_token.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.refresh_token.list(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/user_id/refresh-tokens", None, 1)


def test_users_refreshToken_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.refresh_token.list_.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.refresh_token.list(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/user_id/refresh-tokens", None, 1)


def test_users_refreshToken_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.refresh_token.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.refresh_token.list(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/user_id/refresh-tokens", None, 1)


def test_users_refreshToken_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "users.refresh_token.delete.0"
    client = get_client(test_id)
    client.users.refresh_token.delete(
        user_id="user_id",
    )
    verify_request_count(test_id, "DELETE", "/users/user_id/refresh-tokens", None, 1)


def test_users_refreshToken_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.refresh_token.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.refresh_token.delete(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/user_id/refresh-tokens", None, 1)


def test_users_refreshToken_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.refresh_token.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.refresh_token.delete(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/user_id/refresh-tokens", None, 1)


def test_users_refreshToken_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.refresh_token.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.refresh_token.delete(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/user_id/refresh-tokens", None, 1)


def test_users_refreshToken_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.refresh_token.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.refresh_token.delete(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/user_id/refresh-tokens", None, 1)


def test_users_refreshToken_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.refresh_token.delete.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.refresh_token.delete(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/user_id/refresh-tokens", None, 1)
