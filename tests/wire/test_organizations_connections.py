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


def test_organizations_connections_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "organizations.connections.list_.0"
    client = get_client(test_id)
    client.organizations.connections.list(
        id="id",
        page=1,
        per_page=1,
        include_totals=True,
        is_enabled=True,
    )
    verify_request_count(
        test_id,
        "GET",
        "/organizations/id/connections",
        {"page": "1", "per_page": "1", "include_totals": "true", "is_enabled": "true"},
        1,
    )


def test_organizations_connections_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.connections.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.connections.list(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/connections", None, 1)


def test_organizations_connections_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.connections.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.connections.list(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/connections", None, 1)


def test_organizations_connections_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.connections.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.connections.list(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/connections", None, 1)


def test_organizations_connections_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.connections.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.connections.list(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/connections", None, 1)


def test_organizations_connections_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "organizations.connections.create.0"
    client = get_client(test_id)
    client.organizations.connections.create(
        id="id",
        connection_id="connection_id",
    )
    verify_request_count(test_id, "POST", "/organizations/id/connections", None, 1)


def test_organizations_connections_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.connections.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.connections.create(
            id="id",
            connection_id="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/connections", None, 1)


def test_organizations_connections_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.connections.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.connections.create(
            id="id",
            connection_id="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/connections", None, 1)


def test_organizations_connections_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.connections.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.connections.create(
            id="id",
            connection_id="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/connections", None, 1)


def test_organizations_connections_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.connections.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.connections.create(
            id="id",
            connection_id="x",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/connections", None, 1)


def test_organizations_connections_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "organizations.connections.create.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.organizations.connections.create(
            id="id",
            connection_id="x",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/connections", None, 1)


def test_organizations_connections_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.connections.create.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.connections.create(
            id="id",
            connection_id="x",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/connections", None, 1)


def test_organizations_connections_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "organizations.connections.get.0"
    client = get_client(test_id)
    client.organizations.connections.get(
        id="id",
        connection_id="connection_id",
    )
    verify_request_count(test_id, "GET", "/organizations/id/connections/connection_id", None, 1)


def test_organizations_connections_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.connections.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.connections.get(
            id="id",
            connection_id="connection_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/connections/connection_id", None, 1)


def test_organizations_connections_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.connections.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.connections.get(
            id="id",
            connection_id="connection_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/connections/connection_id", None, 1)


def test_organizations_connections_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.connections.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.connections.get(
            id="id",
            connection_id="connection_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/connections/connection_id", None, 1)


def test_organizations_connections_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.connections.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.connections.get(
            id="id",
            connection_id="connection_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/connections/connection_id", None, 1)


def test_organizations_connections_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "organizations.connections.delete.0"
    client = get_client(test_id)
    client.organizations.connections.delete(
        id="id",
        connection_id="connection_id",
    )
    verify_request_count(test_id, "DELETE", "/organizations/id/connections/connection_id", None, 1)


def test_organizations_connections_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.connections.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.connections.delete(
            id="id",
            connection_id="connection_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/connections/connection_id", None, 1)


def test_organizations_connections_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.connections.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.connections.delete(
            id="id",
            connection_id="connection_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/connections/connection_id", None, 1)


def test_organizations_connections_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.connections.delete.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.connections.delete(
            id="id",
            connection_id="connection_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/connections/connection_id", None, 1)


def test_organizations_connections_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "organizations.connections.update.0"
    client = get_client(test_id)
    client.organizations.connections.update(
        id="id",
        connection_id="connection_id",
    )
    verify_request_count(test_id, "PATCH", "/organizations/id/connections/connection_id", None, 1)


def test_organizations_connections_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.connections.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.connections.update(
            id="id",
            connection_id="connection_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id/connections/connection_id", None, 1)


def test_organizations_connections_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.connections.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.connections.update(
            id="id",
            connection_id="connection_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id/connections/connection_id", None, 1)


def test_organizations_connections_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.connections.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.connections.update(
            id="id",
            connection_id="connection_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id/connections/connection_id", None, 1)


def test_organizations_connections_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.connections.update.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.connections.update(
            id="id",
            connection_id="connection_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id/connections/connection_id", None, 1)
