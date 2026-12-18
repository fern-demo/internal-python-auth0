import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_hooks_secrets_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "hooks.secrets.get.0"
    client = get_client(test_id)
    client.hooks.secrets.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "hooks.secrets.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.hooks.secrets.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "hooks.secrets.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.hooks.secrets.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "hooks.secrets.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.hooks.secrets.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "hooks.secrets.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.hooks.secrets.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "hooks.secrets.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.hooks.secrets.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "hooks.secrets.create.0"
    client = get_client(test_id)
    client.hooks.secrets.create(
        id="id",
        request={"key": "value"},
    )
    verify_request_count(test_id, "POST", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "hooks.secrets.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.hooks.secrets.create(
            id="id",
            request={"string": "string"},
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "hooks.secrets.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.hooks.secrets.create(
            id="id",
            request={"string": "string"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "hooks.secrets.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.hooks.secrets.create(
            id="id",
            request={"string": "string"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "hooks.secrets.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.hooks.secrets.create(
            id="id",
            request={"string": "string"},
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "hooks.secrets.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.hooks.secrets.create(
            id="id",
            request={"string": "string"},
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "hooks.secrets.delete.0"
    client = get_client(test_id)
    client.hooks.secrets.delete(
        id="id",
        request=["string"],
    )
    verify_request_count(test_id, "DELETE", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "hooks.secrets.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.hooks.secrets.delete(
            id="id",
            request=["string", "string"],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "hooks.secrets.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.hooks.secrets.delete(
            id="id",
            request=["string", "string"],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "hooks.secrets.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.hooks.secrets.delete(
            id="id",
            request=["string", "string"],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "hooks.secrets.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.hooks.secrets.delete(
            id="id",
            request=["string", "string"],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "hooks.secrets.update.0"
    client = get_client(test_id)
    client.hooks.secrets.update(
        id="id",
        request={"key": "value"},
    )
    verify_request_count(test_id, "PATCH", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "hooks.secrets.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.hooks.secrets.update(
            id="id",
            request={"string": "string"},
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "hooks.secrets.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.hooks.secrets.update(
            id="id",
            request={"string": "string"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "hooks.secrets.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.hooks.secrets.update(
            id="id",
            request={"string": "string"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "hooks.secrets.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.hooks.secrets.update(
            id="id",
            request={"string": "string"},
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_update_throws_conflict_error() -> None:
    """Test update endpoint error response (ConflictError) with WireMock"""
    test_id = "hooks.secrets.update.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.hooks.secrets.update(
            id="id",
            request={"string": "string"},
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/hooks/id/secrets", None, 1)


def test_hooks_secrets_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "hooks.secrets.update.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.hooks.secrets.update(
            id="id",
            request={"string": "string"},
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/hooks/id/secrets", None, 1)
