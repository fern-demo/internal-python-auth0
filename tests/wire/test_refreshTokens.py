import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_refreshTokens_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "refresh_tokens.list_.0"
    client = get_client(test_id)
    client.refresh_tokens.list(
        user_id="user_id",
        client_id="client_id",
        from_="from",
        take=1,
        fields="fields",
        include_fields=True,
    )
    verify_request_count(
        test_id,
        "GET",
        "/refresh-tokens",
        {
            "user_id": "user_id",
            "client_id": "client_id",
            "from": "from",
            "take": "1",
            "fields": "fields",
            "include_fields": "true",
        },
        1,
    )


def test_refreshTokens_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "refresh_tokens.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.refresh_tokens.list(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/refresh-tokens", {"user_id": "user_id"}, 1)


def test_refreshTokens_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "refresh_tokens.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.refresh_tokens.list(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/refresh-tokens", {"user_id": "user_id"}, 1)


def test_refreshTokens_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "refresh_tokens.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.refresh_tokens.list(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/refresh-tokens", {"user_id": "user_id"}, 1)


def test_refreshTokens_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "refresh_tokens.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.refresh_tokens.list(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/refresh-tokens", {"user_id": "user_id"}, 1)


def test_refreshTokens_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "refresh_tokens.list_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.refresh_tokens.list(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/refresh-tokens", {"user_id": "user_id"}, 1)


def test_refreshTokens_revoke() -> None:
    """Test revoke endpoint with WireMock"""
    test_id = "refresh_tokens.revoke.0"
    client = get_client(test_id)
    client.refresh_tokens.revoke()
    verify_request_count(test_id, "POST", "/refresh-tokens/revoke", None, 1)


def test_refreshTokens_revoke_throws_bad_request_error() -> None:
    """Test revoke endpoint error response (BadRequestError) with WireMock"""
    test_id = "refresh_tokens.revoke.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.refresh_tokens.revoke()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/refresh-tokens/revoke", None, 1)


def test_refreshTokens_revoke_throws_unauthorized_error() -> None:
    """Test revoke endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "refresh_tokens.revoke.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.refresh_tokens.revoke()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/refresh-tokens/revoke", None, 1)


def test_refreshTokens_revoke_throws_forbidden_error() -> None:
    """Test revoke endpoint error response (ForbiddenError) with WireMock"""
    test_id = "refresh_tokens.revoke.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.refresh_tokens.revoke()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/refresh-tokens/revoke", None, 1)


def test_refreshTokens_revoke_throws_too_many_requests_error() -> None:
    """Test revoke endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "refresh_tokens.revoke.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.refresh_tokens.revoke()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/refresh-tokens/revoke", None, 1)


def test_refreshTokens_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "refresh_tokens.get.0"
    client = get_client(test_id)
    client.refresh_tokens.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/refresh-tokens/id", None, 1)


def test_refreshTokens_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "refresh_tokens.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.refresh_tokens.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/refresh-tokens/id", None, 1)


def test_refreshTokens_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "refresh_tokens.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.refresh_tokens.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/refresh-tokens/id", None, 1)


def test_refreshTokens_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "refresh_tokens.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.refresh_tokens.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/refresh-tokens/id", None, 1)


def test_refreshTokens_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "refresh_tokens.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.refresh_tokens.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/refresh-tokens/id", None, 1)


def test_refreshTokens_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "refresh_tokens.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.refresh_tokens.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/refresh-tokens/id", None, 1)


def test_refreshTokens_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "refresh_tokens.delete.0"
    client = get_client(test_id)
    client.refresh_tokens.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/refresh-tokens/id", None, 1)


def test_refreshTokens_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "refresh_tokens.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.refresh_tokens.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/refresh-tokens/id", None, 1)


def test_refreshTokens_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "refresh_tokens.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.refresh_tokens.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/refresh-tokens/id", None, 1)


def test_refreshTokens_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "refresh_tokens.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.refresh_tokens.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/refresh-tokens/id", None, 1)


def test_refreshTokens_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "refresh_tokens.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.refresh_tokens.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/refresh-tokens/id", None, 1)


def test_refreshTokens_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "refresh_tokens.update.0"
    client = get_client(test_id)
    client.refresh_tokens.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/refresh-tokens/id", None, 1)


def test_refreshTokens_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "refresh_tokens.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.refresh_tokens.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/refresh-tokens/id", None, 1)


def test_refreshTokens_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "refresh_tokens.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.refresh_tokens.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/refresh-tokens/id", None, 1)


def test_refreshTokens_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "refresh_tokens.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.refresh_tokens.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/refresh-tokens/id", None, 1)


def test_refreshTokens_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "refresh_tokens.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.refresh_tokens.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/refresh-tokens/id", None, 1)


def test_refreshTokens_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "refresh_tokens.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.refresh_tokens.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/refresh-tokens/id", None, 1)
