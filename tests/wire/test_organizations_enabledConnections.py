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


def test_organizations_enabledConnections_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "organizations.enabled_connections.list_.0"
    client = get_client(test_id)
    client.organizations.enabled_connections.list(
        id="id",
        page=1,
        per_page=1,
        include_totals=True,
    )
    verify_request_count(
        test_id,
        "GET",
        "/organizations/id/enabled_connections",
        {"page": "1", "per_page": "1", "include_totals": "true"},
        1,
    )


def test_organizations_enabledConnections_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.enabled_connections.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.enabled_connections.list(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/enabled_connections", None, 1)


def test_organizations_enabledConnections_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.enabled_connections.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.enabled_connections.list(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/enabled_connections", None, 1)


def test_organizations_enabledConnections_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.enabled_connections.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.enabled_connections.list(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/enabled_connections", None, 1)


def test_organizations_enabledConnections_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.enabled_connections.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.enabled_connections.list(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/enabled_connections", None, 1)


def test_organizations_enabledConnections_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.enabled_connections.list_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.enabled_connections.list(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/enabled_connections", None, 1)


def test_organizations_enabledConnections_add() -> None:
    """Test add endpoint with WireMock"""
    test_id = "organizations.enabled_connections.add.0"
    client = get_client(test_id)
    client.organizations.enabled_connections.add(
        id="id",
        connection_id="connection_id",
    )
    verify_request_count(test_id, "POST", "/organizations/id/enabled_connections", None, 1)


def test_organizations_enabledConnections_add_throws_bad_request_error() -> None:
    """Test add endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.enabled_connections.add.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.enabled_connections.add(
            id="id",
            connection_id="connection_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/enabled_connections", None, 1)


def test_organizations_enabledConnections_add_throws_unauthorized_error() -> None:
    """Test add endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.enabled_connections.add.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.enabled_connections.add(
            id="id",
            connection_id="connection_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/enabled_connections", None, 1)


def test_organizations_enabledConnections_add_throws_forbidden_error() -> None:
    """Test add endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.enabled_connections.add.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.enabled_connections.add(
            id="id",
            connection_id="connection_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/enabled_connections", None, 1)


def test_organizations_enabledConnections_add_throws_not_found_error() -> None:
    """Test add endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.enabled_connections.add.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.enabled_connections.add(
            id="id",
            connection_id="connection_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/enabled_connections", None, 1)


def test_organizations_enabledConnections_add_throws_conflict_error() -> None:
    """Test add endpoint error response (ConflictError) with WireMock"""
    test_id = "organizations.enabled_connections.add.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.organizations.enabled_connections.add(
            id="id",
            connection_id="connection_id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/enabled_connections", None, 1)


def test_organizations_enabledConnections_add_throws_too_many_requests_error() -> None:
    """Test add endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.enabled_connections.add.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.enabled_connections.add(
            id="id",
            connection_id="connection_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/enabled_connections", None, 1)


def test_organizations_enabledConnections_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "organizations.enabled_connections.get.0"
    client = get_client(test_id)
    client.organizations.enabled_connections.get(
        id="id",
        connection_id="connectionId",
    )
    verify_request_count(test_id, "GET", "/organizations/id/enabled_connections/connectionId", None, 1)


def test_organizations_enabledConnections_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.enabled_connections.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.enabled_connections.get(
            id="id",
            connection_id="connectionId",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/enabled_connections/connectionId", None, 1)


def test_organizations_enabledConnections_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.enabled_connections.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.enabled_connections.get(
            id="id",
            connection_id="connectionId",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/enabled_connections/connectionId", None, 1)


def test_organizations_enabledConnections_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.enabled_connections.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.enabled_connections.get(
            id="id",
            connection_id="connectionId",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/enabled_connections/connectionId", None, 1)


def test_organizations_enabledConnections_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.enabled_connections.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.enabled_connections.get(
            id="id",
            connection_id="connectionId",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/enabled_connections/connectionId", None, 1)


def test_organizations_enabledConnections_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "organizations.enabled_connections.delete.0"
    client = get_client(test_id)
    client.organizations.enabled_connections.delete(
        id="id",
        connection_id="connectionId",
    )
    verify_request_count(test_id, "DELETE", "/organizations/id/enabled_connections/connectionId", None, 1)


def test_organizations_enabledConnections_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.enabled_connections.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.enabled_connections.delete(
            id="id",
            connection_id="connectionId",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/enabled_connections/connectionId", None, 1)


def test_organizations_enabledConnections_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.enabled_connections.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.enabled_connections.delete(
            id="id",
            connection_id="connectionId",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/enabled_connections/connectionId", None, 1)


def test_organizations_enabledConnections_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.enabled_connections.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.enabled_connections.delete(
            id="id",
            connection_id="connectionId",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/enabled_connections/connectionId", None, 1)


def test_organizations_enabledConnections_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.enabled_connections.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.enabled_connections.delete(
            id="id",
            connection_id="connectionId",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/enabled_connections/connectionId", None, 1)


def test_organizations_enabledConnections_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.enabled_connections.delete.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.enabled_connections.delete(
            id="id",
            connection_id="connectionId",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/enabled_connections/connectionId", None, 1)


def test_organizations_enabledConnections_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "organizations.enabled_connections.update.0"
    client = get_client(test_id)
    client.organizations.enabled_connections.update(
        id="id",
        connection_id="connectionId",
    )
    verify_request_count(test_id, "PATCH", "/organizations/id/enabled_connections/connectionId", None, 1)


def test_organizations_enabledConnections_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.enabled_connections.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.enabled_connections.update(
            id="id",
            connection_id="connectionId",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id/enabled_connections/connectionId", None, 1)


def test_organizations_enabledConnections_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.enabled_connections.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.enabled_connections.update(
            id="id",
            connection_id="connectionId",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id/enabled_connections/connectionId", None, 1)


def test_organizations_enabledConnections_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.enabled_connections.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.enabled_connections.update(
            id="id",
            connection_id="connectionId",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id/enabled_connections/connectionId", None, 1)


def test_organizations_enabledConnections_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.enabled_connections.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.enabled_connections.update(
            id="id",
            connection_id="connectionId",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id/enabled_connections/connectionId", None, 1)


def test_organizations_enabledConnections_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.enabled_connections.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.enabled_connections.update(
            id="id",
            connection_id="connectionId",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id/enabled_connections/connectionId", None, 1)
