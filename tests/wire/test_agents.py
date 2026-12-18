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


def test_agents_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "agents.list_.0"
    client = get_client(test_id)
    client.agents.list(
        from_="from",
        take=1,
    )
    verify_request_count(test_id, "GET", "/agents", {"from": "from", "take": "1"}, 1)


def test_agents_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "agents.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.agents.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/agents", None, 1)


def test_agents_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "agents.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.agents.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/agents", None, 1)


def test_agents_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "agents.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.agents.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/agents", None, 1)


def test_agents_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "agents.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.agents.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/agents", None, 1)


def test_agents_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "agents.create.0"
    client = get_client(test_id)
    client.agents.create(
        name="name",
    )
    verify_request_count(test_id, "POST", "/agents", None, 1)


def test_agents_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "agents.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.agents.create(
            name="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/agents", None, 1)


def test_agents_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "agents.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.agents.create(
            name="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/agents", None, 1)


def test_agents_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "agents.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.agents.create(
            name="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/agents", None, 1)


def test_agents_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "agents.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.agents.create(
            name="x",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/agents", None, 1)


def test_agents_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "agents.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.agents.create(
            name="x",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/agents", None, 1)


def test_agents_read() -> None:
    """Test read endpoint with WireMock"""
    test_id = "agents.read.0"
    client = get_client(test_id)
    client.agents.read(
        id="id",
    )
    verify_request_count(test_id, "GET", "/agents/id", None, 1)


def test_agents_read_throws_unauthorized_error() -> None:
    """Test read endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "agents.read.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.agents.read(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/agents/id", None, 1)


def test_agents_read_throws_forbidden_error() -> None:
    """Test read endpoint error response (ForbiddenError) with WireMock"""
    test_id = "agents.read.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.agents.read(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/agents/id", None, 1)


def test_agents_read_throws_not_found_error() -> None:
    """Test read endpoint error response (NotFoundError) with WireMock"""
    test_id = "agents.read.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.agents.read(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/agents/id", None, 1)


def test_agents_read_throws_too_many_requests_error() -> None:
    """Test read endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "agents.read.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.agents.read(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/agents/id", None, 1)


def test_agents_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "agents.delete.0"
    client = get_client(test_id)
    client.agents.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/agents/id", None, 1)


def test_agents_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "agents.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.agents.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/agents/id", None, 1)


def test_agents_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "agents.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.agents.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/agents/id", None, 1)


def test_agents_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "agents.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.agents.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/agents/id", None, 1)


def test_agents_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "agents.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.agents.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/agents/id", None, 1)


def test_agents_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "agents.update.0"
    client = get_client(test_id)
    client.agents.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/agents/id", None, 1)


def test_agents_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "agents.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.agents.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/agents/id", None, 1)


def test_agents_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "agents.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.agents.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/agents/id", None, 1)


def test_agents_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "agents.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.agents.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/agents/id", None, 1)


def test_agents_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "agents.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.agents.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/agents/id", None, 1)


def test_agents_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "agents.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.agents.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/agents/id", None, 1)
