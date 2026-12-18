import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    ActionTrigger,
    BadRequestError,
    ForbiddenError,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_actions_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "actions.list_.0"
    client = get_client(test_id)
    client.actions.list(
        trigger_id="post-login",
        action_name="actionName",
        deployed=True,
        page=1,
        per_page=1,
        installed=True,
    )
    verify_request_count(
        test_id,
        "GET",
        "/actions/actions",
        {
            "triggerId": "post-login",
            "actionName": "actionName",
            "deployed": "true",
            "page": "1",
            "per_page": "1",
            "installed": "true",
        },
        1,
    )


def test_actions_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/actions", None, 1)


def test_actions_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/actions", None, 1)


def test_actions_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/actions", None, 1)


def test_actions_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/actions", None, 1)


def test_actions_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "actions.create.0"
    client = get_client(test_id)
    client.actions.create(
        name="name",
        supported_triggers=[
            ActionTrigger(
                id="post-login",
            )
        ],
    )
    verify_request_count(test_id, "POST", "/actions/actions", None, 1)


def test_actions_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.create(
            name="my-action",
            supported_triggers=[
                ActionTrigger(
                    id="post-login",
                ),
                ActionTrigger(
                    id="post-login",
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/actions", None, 1)


def test_actions_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.create(
            name="my-action",
            supported_triggers=[
                ActionTrigger(
                    id="post-login",
                ),
                ActionTrigger(
                    id="post-login",
                ),
            ],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/actions", None, 1)


def test_actions_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.create(
            name="my-action",
            supported_triggers=[
                ActionTrigger(
                    id="post-login",
                ),
                ActionTrigger(
                    id="post-login",
                ),
            ],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/actions", None, 1)


def test_actions_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.create.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.create(
            name="my-action",
            supported_triggers=[
                ActionTrigger(
                    id="post-login",
                ),
                ActionTrigger(
                    id="post-login",
                ),
            ],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/actions", None, 1)


def test_actions_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "actions.get.0"
    client = get_client(test_id)
    client.actions.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/actions/actions/id", None, 1)


def test_actions_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/actions/id", None, 1)


def test_actions_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/actions/id", None, 1)


def test_actions_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/actions/id", None, 1)


def test_actions_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "actions.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.actions.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/actions/id", None, 1)


def test_actions_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/actions/actions/id", None, 1)


def test_actions_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "actions.delete.0"
    client = get_client(test_id)
    client.actions.delete(
        id="id",
        force=True,
    )
    verify_request_count(test_id, "DELETE", "/actions/actions/id", {"force": "true"}, 1)


def test_actions_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/actions/actions/id", None, 1)


def test_actions_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/actions/actions/id", None, 1)


def test_actions_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/actions/actions/id", None, 1)


def test_actions_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "actions.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.actions.delete(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/actions/actions/id", None, 1)


def test_actions_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.delete.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/actions/actions/id", None, 1)


def test_actions_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "actions.update.0"
    client = get_client(test_id)
    client.actions.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/actions/actions/id", None, 1)


def test_actions_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/actions/actions/id", None, 1)


def test_actions_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/actions/actions/id", None, 1)


def test_actions_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/actions/actions/id", None, 1)


def test_actions_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "actions.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.actions.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/actions/actions/id", None, 1)


def test_actions_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/actions/actions/id", None, 1)


def test_actions_deploy() -> None:
    """Test deploy endpoint with WireMock"""
    test_id = "actions.deploy.0"
    client = get_client(test_id)
    client.actions.deploy(
        id="id",
    )
    verify_request_count(test_id, "POST", "/actions/actions/id/deploy", None, 1)


def test_actions_deploy_throws_bad_request_error() -> None:
    """Test deploy endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.deploy.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.deploy(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/actions/id/deploy", None, 1)


def test_actions_deploy_throws_unauthorized_error() -> None:
    """Test deploy endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.deploy.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.deploy(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/actions/id/deploy", None, 1)


def test_actions_deploy_throws_forbidden_error() -> None:
    """Test deploy endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.deploy.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.deploy(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/actions/id/deploy", None, 1)


def test_actions_deploy_throws_too_many_requests_error() -> None:
    """Test deploy endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.deploy.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.deploy(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/actions/id/deploy", None, 1)


def test_actions_test() -> None:
    """Test test endpoint with WireMock"""
    test_id = "actions.test.0"
    client = get_client(test_id)
    client.actions.test(
        id="id",
        payload={"key": "value"},
    )
    verify_request_count(test_id, "POST", "/actions/actions/id/test", None, 1)


def test_actions_test_throws_bad_request_error() -> None:
    """Test test endpoint error response (BadRequestError) with WireMock"""
    test_id = "actions.test.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.actions.test(
            id="id",
            payload={"payload": {"key": "value"}},
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/actions/id/test", None, 1)


def test_actions_test_throws_unauthorized_error() -> None:
    """Test test endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "actions.test.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.actions.test(
            id="id",
            payload={"payload": {"key": "value"}},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/actions/id/test", None, 1)


def test_actions_test_throws_forbidden_error() -> None:
    """Test test endpoint error response (ForbiddenError) with WireMock"""
    test_id = "actions.test.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.actions.test(
            id="id",
            payload={"payload": {"key": "value"}},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/actions/id/test", None, 1)


def test_actions_test_throws_too_many_requests_error() -> None:
    """Test test endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "actions.test.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.actions.test(
            id="id",
            payload={"payload": {"key": "value"}},
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/actions/actions/id/test", None, 1)
