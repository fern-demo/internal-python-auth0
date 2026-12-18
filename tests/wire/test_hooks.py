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


def test_hooks_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "hooks.list_.0"
    client = get_client(test_id)
    client.hooks.list(
        page=1,
        per_page=1,
        include_totals=True,
        enabled=True,
        fields="fields",
        trigger_id="credentials-exchange",
    )
    verify_request_count(
        test_id,
        "GET",
        "/hooks",
        {
            "page": "1",
            "per_page": "1",
            "include_totals": "true",
            "enabled": "true",
            "fields": "fields",
            "triggerId": "credentials-exchange",
        },
        1,
    )


def test_hooks_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "hooks.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.hooks.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/hooks", None, 1)


def test_hooks_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "hooks.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.hooks.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/hooks", None, 1)


def test_hooks_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "hooks.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.hooks.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/hooks", None, 1)


def test_hooks_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "hooks.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.hooks.list()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/hooks", None, 1)


def test_hooks_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "hooks.list_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.hooks.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/hooks", None, 1)


def test_hooks_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "hooks.create.0"
    client = get_client(test_id)
    client.hooks.create(
        name="name",
        script="script",
        trigger_id="credentials-exchange",
    )
    verify_request_count(test_id, "POST", "/hooks", None, 1)


def test_hooks_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "hooks.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.hooks.create(
            name="my-hook",
            script="module.exports = function(client, scope, audience, context, cb) cb(null, access_token); };",
            trigger_id="credentials-exchange",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/hooks", None, 1)


def test_hooks_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "hooks.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.hooks.create(
            name="my-hook",
            script="module.exports = function(client, scope, audience, context, cb) cb(null, access_token); };",
            trigger_id="credentials-exchange",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/hooks", None, 1)


def test_hooks_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "hooks.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.hooks.create(
            name="my-hook",
            script="module.exports = function(client, scope, audience, context, cb) cb(null, access_token); };",
            trigger_id="credentials-exchange",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/hooks", None, 1)


def test_hooks_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "hooks.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.hooks.create(
            name="my-hook",
            script="module.exports = function(client, scope, audience, context, cb) cb(null, access_token); };",
            trigger_id="credentials-exchange",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/hooks", None, 1)


def test_hooks_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "hooks.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.hooks.create(
            name="my-hook",
            script="module.exports = function(client, scope, audience, context, cb) cb(null, access_token); };",
            trigger_id="credentials-exchange",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/hooks", None, 1)


def test_hooks_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "hooks.get.0"
    client = get_client(test_id)
    client.hooks.get(
        id="id",
        fields="fields",
    )
    verify_request_count(test_id, "GET", "/hooks/id", {"fields": "fields"}, 1)


def test_hooks_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "hooks.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.hooks.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/hooks/id", None, 1)


def test_hooks_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "hooks.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.hooks.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/hooks/id", None, 1)


def test_hooks_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "hooks.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.hooks.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/hooks/id", None, 1)


def test_hooks_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "hooks.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.hooks.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/hooks/id", None, 1)


def test_hooks_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "hooks.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.hooks.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/hooks/id", None, 1)


def test_hooks_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "hooks.delete.0"
    client = get_client(test_id)
    client.hooks.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/hooks/id", None, 1)


def test_hooks_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "hooks.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.hooks.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/hooks/id", None, 1)


def test_hooks_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "hooks.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.hooks.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/hooks/id", None, 1)


def test_hooks_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "hooks.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.hooks.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/hooks/id", None, 1)


def test_hooks_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "hooks.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.hooks.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/hooks/id", None, 1)


def test_hooks_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "hooks.update.0"
    client = get_client(test_id)
    client.hooks.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/hooks/id", None, 1)


def test_hooks_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "hooks.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.hooks.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/hooks/id", None, 1)


def test_hooks_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "hooks.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.hooks.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/hooks/id", None, 1)


def test_hooks_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "hooks.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.hooks.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/hooks/id", None, 1)


def test_hooks_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "hooks.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.hooks.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/hooks/id", None, 1)


def test_hooks_update_throws_conflict_error() -> None:
    """Test update endpoint error response (ConflictError) with WireMock"""
    test_id = "hooks.update.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.hooks.update(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/hooks/id", None, 1)


def test_hooks_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "hooks.update.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.hooks.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/hooks/id", None, 1)
