import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_sessions_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "sessions.get.0"
    client = get_client(test_id)
    client.sessions.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/sessions/id", None, 1)


def test_sessions_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sessions.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.sessions.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/sessions/id", None, 1)


def test_sessions_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "sessions.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.sessions.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/sessions/id", None, 1)


def test_sessions_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "sessions.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.sessions.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/sessions/id", None, 1)


def test_sessions_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sessions.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.sessions.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/sessions/id", None, 1)


def test_sessions_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "sessions.delete.0"
    client = get_client(test_id)
    client.sessions.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/sessions/id", None, 1)


def test_sessions_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "sessions.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.sessions.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/sessions/id", None, 1)


def test_sessions_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sessions.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.sessions.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/sessions/id", None, 1)


def test_sessions_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "sessions.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.sessions.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/sessions/id", None, 1)


def test_sessions_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sessions.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.sessions.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/sessions/id", None, 1)


def test_sessions_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "sessions.update.0"
    client = get_client(test_id)
    client.sessions.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/sessions/id", None, 1)


def test_sessions_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "sessions.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.sessions.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/sessions/id", None, 1)


def test_sessions_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sessions.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.sessions.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/sessions/id", None, 1)


def test_sessions_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "sessions.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.sessions.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/sessions/id", None, 1)


def test_sessions_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "sessions.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.sessions.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/sessions/id", None, 1)


def test_sessions_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sessions.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.sessions.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/sessions/id", None, 1)


def test_sessions_revoke() -> None:
    """Test revoke endpoint with WireMock"""
    test_id = "sessions.revoke.0"
    client = get_client(test_id)
    client.sessions.revoke(
        id="id",
    )
    verify_request_count(test_id, "POST", "/sessions/id/revoke", None, 1)


def test_sessions_revoke_throws_bad_request_error() -> None:
    """Test revoke endpoint error response (BadRequestError) with WireMock"""
    test_id = "sessions.revoke.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.sessions.revoke(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/sessions/id/revoke", None, 1)


def test_sessions_revoke_throws_unauthorized_error() -> None:
    """Test revoke endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sessions.revoke.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.sessions.revoke(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/sessions/id/revoke", None, 1)


def test_sessions_revoke_throws_forbidden_error() -> None:
    """Test revoke endpoint error response (ForbiddenError) with WireMock"""
    test_id = "sessions.revoke.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.sessions.revoke(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/sessions/id/revoke", None, 1)


def test_sessions_revoke_throws_not_found_error() -> None:
    """Test revoke endpoint error response (NotFoundError) with WireMock"""
    test_id = "sessions.revoke.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.sessions.revoke(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/sessions/id/revoke", None, 1)


def test_sessions_revoke_throws_too_many_requests_error() -> None:
    """Test revoke endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sessions.revoke.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.sessions.revoke(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/sessions/id/revoke", None, 1)
