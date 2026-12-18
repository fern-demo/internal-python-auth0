import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    PreconditionFailedError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_actions_modules_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "actions.modules.list_.0"
    client = get_client(test_id)
    client.actions.modules.list(
        page=1,
        per_page=1,
    )
    verify_request_count(test_id, "GET", "/actions/modules", {"page": "1", "per_page": "1"}, 1)


def test_actions_modules_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.modules.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.modules.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules", None, 1)


def test_actions_modules_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.modules.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.modules.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules", None, 1)


def test_actions_modules_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.modules.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.modules.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules", None, 1)


def test_actions_modules_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.modules.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.modules.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules", None, 1)


def test_actions_modules_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "actions.modules.create.0"
    client = get_client(test_id)
    client.actions.modules.create(
        name="name",
        code="code",
    )
    verify_request_count(test_id, "POST", "/actions/modules", None, 1)


def test_actions_modules_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.modules.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.modules.create(
            name="name",
            code="code",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/modules", None, 1)


def test_actions_modules_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.modules.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.modules.create(
            name="name",
            code="code",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/modules", None, 1)


def test_actions_modules_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.modules.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.modules.create(
            name="name",
            code="code",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/modules", None, 1)


def test_actions_modules_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "actions.modules.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.actions.modules.create(
            name="name",
            code="code",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/modules", None, 1)


def test_actions_modules_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.modules.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.modules.create(
            name="name",
            code="code",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/modules", None, 1)


def test_actions_modules_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "actions.modules.get.0"
    client = get_client(test_id)
    client.actions.modules.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/actions/modules/id", None, 1)


def test_actions_modules_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.modules.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.modules.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id", None, 1)


def test_actions_modules_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.modules.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.modules.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id", None, 1)


def test_actions_modules_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.modules.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.modules.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id", None, 1)


def test_actions_modules_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "actions.modules.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.actions.modules.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id", None, 1)


def test_actions_modules_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.modules.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.modules.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id", None, 1)


def test_actions_modules_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "actions.modules.delete.0"
    client = get_client(test_id)
    client.actions.modules.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/actions/modules/id", None, 1)


def test_actions_modules_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.modules.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.modules.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/actions/modules/id", None, 1)


def test_actions_modules_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.modules.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.modules.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/actions/modules/id", None, 1)


def test_actions_modules_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.modules.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.modules.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/actions/modules/id", None, 1)


def test_actions_modules_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "actions.modules.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.actions.modules.delete(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/actions/modules/id", None, 1)


def test_actions_modules_delete_throws_precondition_failed_error() -> None:
    """Test delete endpoint error response (PreconditionFailedError) with WireMock"""
    test_id = "actions.modules.delete.5"
    client = get_client(test_id)
    with pytest.raises(PreconditionFailedError) as exc_info:
        client.actions.modules.delete(
            id="id",
        )
    assert exc_info.value.status_code == 412
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/actions/modules/id", None, 1)


def test_actions_modules_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.modules.delete.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.modules.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/actions/modules/id", None, 1)


def test_actions_modules_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "actions.modules.update.0"
    client = get_client(test_id)
    client.actions.modules.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/actions/modules/id", None, 1)


def test_actions_modules_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.modules.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.modules.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/actions/modules/id", None, 1)


def test_actions_modules_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.modules.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.modules.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/actions/modules/id", None, 1)


def test_actions_modules_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.modules.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.modules.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/actions/modules/id", None, 1)


def test_actions_modules_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "actions.modules.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.actions.modules.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/actions/modules/id", None, 1)


def test_actions_modules_update_throws_conflict_error() -> None:
    """Test update endpoint error response (ConflictError) with WireMock"""
    test_id = "actions.modules.update.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.actions.modules.update(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/actions/modules/id", None, 1)


def test_actions_modules_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.modules.update.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.modules.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/actions/modules/id", None, 1)


def test_actions_modules_list_actions() -> None:
    """Test listActions endpoint with WireMock"""
    test_id = "actions.modules.list_actions.0"
    client = get_client(test_id)
    client.actions.modules.list_actions(
        id="id",
        page=1,
        per_page=1,
    )
    verify_request_count(test_id, "GET", "/actions/modules/id/actions", {"page": "1", "per_page": "1"}, 1)


def test_actions_modules_list_actions_throws_bad_request_error() -> None:
    """Test listActions endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.modules.list_actions.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.modules.list_actions(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id/actions", None, 1)


def test_actions_modules_list_actions_throws_unauthorized_error() -> None:
    """Test listActions endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.modules.list_actions.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.modules.list_actions(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id/actions", None, 1)


def test_actions_modules_list_actions_throws_forbidden_error() -> None:
    """Test listActions endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.modules.list_actions.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.modules.list_actions(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id/actions", None, 1)


def test_actions_modules_list_actions_throws_not_found_error() -> None:
    """Test listActions endpoint error response (NotFoundError) with WireMock"""
    test_id = "actions.modules.list_actions.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.actions.modules.list_actions(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id/actions", None, 1)


def test_actions_modules_list_actions_throws_too_many_requests_error() -> None:
    """Test listActions endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.modules.list_actions.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.modules.list_actions(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id/actions", None, 1)


def test_actions_modules_rollback() -> None:
    """Test rollback endpoint with WireMock"""
    test_id = "actions.modules.rollback.0"
    client = get_client(test_id)
    client.actions.modules.rollback(
        id="id",
        module_version_id="module_version_id",
    )
    verify_request_count(test_id, "POST", "/actions/modules/id/rollback", None, 1)


def test_actions_modules_rollback_throws_bad_request_error() -> None:
    """Test rollback endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.modules.rollback.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.modules.rollback(
            id="id",
            module_version_id="module_version_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/modules/id/rollback", None, 1)


def test_actions_modules_rollback_throws_unauthorized_error() -> None:
    """Test rollback endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.modules.rollback.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.modules.rollback(
            id="id",
            module_version_id="module_version_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/modules/id/rollback", None, 1)


def test_actions_modules_rollback_throws_forbidden_error() -> None:
    """Test rollback endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.modules.rollback.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.modules.rollback(
            id="id",
            module_version_id="module_version_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/modules/id/rollback", None, 1)


def test_actions_modules_rollback_throws_not_found_error() -> None:
    """Test rollback endpoint error response (NotFoundError) with WireMock"""
    test_id = "actions.modules.rollback.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.actions.modules.rollback(
            id="id",
            module_version_id="module_version_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/modules/id/rollback", None, 1)


def test_actions_modules_rollback_throws_conflict_error() -> None:
    """Test rollback endpoint error response (ConflictError) with WireMock"""
    test_id = "actions.modules.rollback.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.actions.modules.rollback(
            id="id",
            module_version_id="module_version_id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/modules/id/rollback", None, 1)


def test_actions_modules_rollback_throws_too_many_requests_error() -> None:
    """Test rollback endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.modules.rollback.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.modules.rollback(
            id="id",
            module_version_id="module_version_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/modules/id/rollback", None, 1)
