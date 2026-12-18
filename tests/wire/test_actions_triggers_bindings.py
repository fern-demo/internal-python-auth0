import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_actions_triggers_bindings_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "actions.triggers.bindings.list_.0"
    client = get_client(test_id)
    client.actions.triggers.bindings.list(
        trigger_id="post-login",
        page=1,
        per_page=1,
    )
    verify_request_count(test_id, "GET", "/actions/triggers/post-login/bindings", {"page": "1", "per_page": "1"}, 1)


def test_actions_triggers_bindings_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.triggers.bindings.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.triggers.bindings.list(
            trigger_id="post-login",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/triggers/post-login/bindings", None, 1)


def test_actions_triggers_bindings_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.triggers.bindings.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.triggers.bindings.list(
            trigger_id="post-login",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/triggers/post-login/bindings", None, 1)


def test_actions_triggers_bindings_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.triggers.bindings.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.triggers.bindings.list(
            trigger_id="post-login",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/triggers/post-login/bindings", None, 1)


def test_actions_triggers_bindings_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.triggers.bindings.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.triggers.bindings.list(
            trigger_id="post-login",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/triggers/post-login/bindings", None, 1)


def test_actions_triggers_bindings_update_many() -> None:
    """Test updateMany endpoint with WireMock"""
    test_id = "actions.triggers.bindings.update_many.0"
    client = get_client(test_id)
    client.actions.triggers.bindings.update_many(
        trigger_id="post-login",
    )
    verify_request_count(test_id, "PATCH", "/actions/triggers/post-login/bindings", None, 1)


def test_actions_triggers_bindings_update_many_throws_bad_request_error() -> None:
    """Test updateMany endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.triggers.bindings.update_many.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.triggers.bindings.update_many(
            trigger_id="post-login",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/actions/triggers/post-login/bindings", None, 1)


def test_actions_triggers_bindings_update_many_throws_unauthorized_error() -> None:
    """Test updateMany endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.triggers.bindings.update_many.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.triggers.bindings.update_many(
            trigger_id="post-login",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/actions/triggers/post-login/bindings", None, 1)


def test_actions_triggers_bindings_update_many_throws_forbidden_error() -> None:
    """Test updateMany endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.triggers.bindings.update_many.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.triggers.bindings.update_many(
            trigger_id="post-login",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/actions/triggers/post-login/bindings", None, 1)


def test_actions_triggers_bindings_update_many_throws_too_many_requests_error() -> None:
    """Test updateMany endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.triggers.bindings.update_many.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.triggers.bindings.update_many(
            trigger_id="post-login",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/actions/triggers/post-login/bindings", None, 1)
