import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    DeployActionVersionRequestContent,
    ForbiddenError,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_actions_versions_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "actions.versions.list_.0"
    client = get_client(test_id)
    client.actions.versions.list(
        action_id="actionId",
        page=1,
        per_page=1,
    )
    verify_request_count(test_id, "GET", "/actions/actions/actionId/versions", {"page": "1", "per_page": "1"}, 1)


def test_actions_versions_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.versions.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.versions.list(
            action_id="actionId",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/actions/actionId/versions", None, 1)


def test_actions_versions_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.versions.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.versions.list(
            action_id="actionId",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/actions/actionId/versions", None, 1)


def test_actions_versions_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.versions.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.versions.list(
            action_id="actionId",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/actions/actionId/versions", None, 1)


def test_actions_versions_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.versions.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.versions.list(
            action_id="actionId",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/actions/actionId/versions", None, 1)


def test_actions_versions_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "actions.versions.get.0"
    client = get_client(test_id)
    client.actions.versions.get(
        action_id="actionId",
        id="id",
    )
    verify_request_count(test_id, "GET", "/actions/actions/actionId/versions/id", None, 1)


def test_actions_versions_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.versions.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.versions.get(
            action_id="actionId",
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/actions/actionId/versions/id", None, 1)


def test_actions_versions_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.versions.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.versions.get(
            action_id="actionId",
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/actions/actionId/versions/id", None, 1)


def test_actions_versions_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.versions.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.versions.get(
            action_id="actionId",
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/actions/actionId/versions/id", None, 1)


def test_actions_versions_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "actions.versions.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.actions.versions.get(
            action_id="actionId",
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/actions/actionId/versions/id", None, 1)


def test_actions_versions_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.versions.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.versions.get(
            action_id="actionId",
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/actions/actionId/versions/id", None, 1)


def test_actions_versions_deploy() -> None:
    """Test deploy endpoint with WireMock"""
    test_id = "actions.versions.deploy.0"
    client = get_client(test_id)
    client.actions.versions.deploy(
        action_id="actionId",
        id="id",
        request=DeployActionVersionRequestContent(),
    )
    verify_request_count(test_id, "POST", "/actions/actions/actionId/versions/id/deploy", None, 1)


def test_actions_versions_deploy_throws_bad_request_error() -> None:
    """Test deploy endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.versions.deploy.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.versions.deploy(
            action_id="actionId",
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/actions/actionId/versions/id/deploy", None, 1)


def test_actions_versions_deploy_throws_unauthorized_error() -> None:
    """Test deploy endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.versions.deploy.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.versions.deploy(
            action_id="actionId",
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/actions/actionId/versions/id/deploy", None, 1)


def test_actions_versions_deploy_throws_forbidden_error() -> None:
    """Test deploy endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.versions.deploy.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.versions.deploy(
            action_id="actionId",
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/actions/actionId/versions/id/deploy", None, 1)


def test_actions_versions_deploy_throws_too_many_requests_error() -> None:
    """Test deploy endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.versions.deploy.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.versions.deploy(
            action_id="actionId",
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/actions/actionId/versions/id/deploy", None, 1)
