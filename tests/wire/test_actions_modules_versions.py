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


def test_actions_modules_versions_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "actions.modules.versions.list_.0"
    client = get_client(test_id)
    client.actions.modules.versions.list(
        id="id",
        page=1,
        per_page=1,
    )
    verify_request_count(test_id, "GET", "/actions/modules/id/versions", {"page": "1", "per_page": "1"}, 1)


def test_actions_modules_versions_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.modules.versions.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.modules.versions.list(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id/versions", None, 1)


def test_actions_modules_versions_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.modules.versions.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.modules.versions.list(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id/versions", None, 1)


def test_actions_modules_versions_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.modules.versions.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.modules.versions.list(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id/versions", None, 1)


def test_actions_modules_versions_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "actions.modules.versions.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.actions.modules.versions.list(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id/versions", None, 1)


def test_actions_modules_versions_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.modules.versions.list_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.modules.versions.list(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id/versions", None, 1)


def test_actions_modules_versions_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "actions.modules.versions.create.0"
    client = get_client(test_id)
    client.actions.modules.versions.create(
        id="id",
    )
    verify_request_count(test_id, "POST", "/actions/modules/id/versions", None, 1)


def test_actions_modules_versions_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.modules.versions.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.modules.versions.create(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/modules/id/versions", None, 1)


def test_actions_modules_versions_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.modules.versions.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.modules.versions.create(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/modules/id/versions", None, 1)


def test_actions_modules_versions_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.modules.versions.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.modules.versions.create(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/modules/id/versions", None, 1)


def test_actions_modules_versions_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "actions.modules.versions.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.actions.modules.versions.create(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/modules/id/versions", None, 1)


def test_actions_modules_versions_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "actions.modules.versions.create.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.actions.modules.versions.create(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/modules/id/versions", None, 1)


def test_actions_modules_versions_create_throws_precondition_failed_error() -> None:
    """Test create endpoint error response (PreconditionFailedError) with WireMock"""
    test_id = "actions.modules.versions.create.6"
    client = get_client(test_id)
    with pytest.raises(PreconditionFailedError) as exc_info:
        client.actions.modules.versions.create(
            id="id",
        )
    assert exc_info.value.status_code == 412
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/modules/id/versions", None, 1)


def test_actions_modules_versions_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "actions.modules.versions.get.0"
    client = get_client(test_id)
    client.actions.modules.versions.get(
        id="id",
        version_id="versionId",
    )
    verify_request_count(test_id, "GET", "/actions/modules/id/versions/versionId", None, 1)


def test_actions_modules_versions_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.modules.versions.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.modules.versions.get(
            id="id",
            version_id="versionId",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id/versions/versionId", None, 1)


def test_actions_modules_versions_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.modules.versions.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.modules.versions.get(
            id="id",
            version_id="versionId",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id/versions/versionId", None, 1)


def test_actions_modules_versions_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.modules.versions.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.modules.versions.get(
            id="id",
            version_id="versionId",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id/versions/versionId", None, 1)


def test_actions_modules_versions_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "actions.modules.versions.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.actions.modules.versions.get(
            id="id",
            version_id="versionId",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id/versions/versionId", None, 1)


def test_actions_modules_versions_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.modules.versions.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.modules.versions.get(
            id="id",
            version_id="versionId",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/modules/id/versions/versionId", None, 1)
