import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    CreateScimConfigurationRequestContent,
    ForbiddenError,
    NotFoundError,
    ScimMappingItem,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_connections_scimConfiguration_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "connections.scim_configuration.list_.0"
    client = get_client(test_id)
    client.connections.scim_configuration.list(
        from_="from",
        take=1,
    )
    verify_request_count(test_id, "GET", "/connections-scim-configurations", {"from": "from", "take": "1"}, 1)


def test_connections_scimConfiguration_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.scim_configuration.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.scim_configuration.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections-scim-configurations", None, 1)


def test_connections_scimConfiguration_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.scim_configuration.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.scim_configuration.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections-scim-configurations", None, 1)


def test_connections_scimConfiguration_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.scim_configuration.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.scim_configuration.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections-scim-configurations", None, 1)


def test_connections_scimConfiguration_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "connections.scim_configuration.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.connections.scim_configuration.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections-scim-configurations", None, 1)


def test_connections_scimConfiguration_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "connections.scim_configuration.get.0"
    client = get_client(test_id)
    client.connections.scim_configuration.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/connections/id/scim-configuration", None, 1)


def test_connections_scimConfiguration_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.scim_configuration.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.scim_configuration.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/scim-configuration", None, 1)


def test_connections_scimConfiguration_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.scim_configuration.get.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.scim_configuration.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/scim-configuration", None, 1)


def test_connections_scimConfiguration_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "connections.scim_configuration.create.0"
    client = get_client(test_id)
    client.connections.scim_configuration.create(
        id="id",
        request=CreateScimConfigurationRequestContent(),
    )
    verify_request_count(test_id, "POST", "/connections/id/scim-configuration", None, 1)


def test_connections_scimConfiguration_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.scim_configuration.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.scim_configuration.create(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/scim-configuration", None, 1)


def test_connections_scimConfiguration_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.scim_configuration.create.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.scim_configuration.create(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/scim-configuration", None, 1)


def test_connections_scimConfiguration_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "connections.scim_configuration.create.3"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.connections.scim_configuration.create(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/scim-configuration", None, 1)


def test_connections_scimConfiguration_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "connections.scim_configuration.delete.0"
    client = get_client(test_id)
    client.connections.scim_configuration.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/connections/id/scim-configuration", None, 1)


def test_connections_scimConfiguration_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.scim_configuration.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.scim_configuration.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/scim-configuration", None, 1)


def test_connections_scimConfiguration_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.scim_configuration.delete.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.scim_configuration.delete(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/scim-configuration", None, 1)


def test_connections_scimConfiguration_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "connections.scim_configuration.update.0"
    client = get_client(test_id)
    client.connections.scim_configuration.update(
        id="id",
        user_id_attribute="user_id_attribute",
        mapping=[ScimMappingItem()],
    )
    verify_request_count(test_id, "PATCH", "/connections/id/scim-configuration", None, 1)


def test_connections_scimConfiguration_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.scim_configuration.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.scim_configuration.update(
            id="id",
            user_id_attribute="user_id_attribute",
            mapping=[ScimMappingItem(), ScimMappingItem()],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/connections/id/scim-configuration", None, 1)


def test_connections_scimConfiguration_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.scim_configuration.update.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.scim_configuration.update(
            id="id",
            user_id_attribute="user_id_attribute",
            mapping=[ScimMappingItem(), ScimMappingItem()],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/connections/id/scim-configuration", None, 1)


def test_connections_scimConfiguration_get_default_mapping() -> None:
    """Test getDefaultMapping endpoint with WireMock"""
    test_id = "connections.scim_configuration.get_default_mapping.0"
    client = get_client(test_id)
    client.connections.scim_configuration.get_default_mapping(
        id="id",
    )
    verify_request_count(test_id, "GET", "/connections/id/scim-configuration/default-mapping", None, 1)


def test_connections_scimConfiguration_get_default_mapping_throws_bad_request_error() -> None:
    """Test getDefaultMapping endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.scim_configuration.get_default_mapping.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.scim_configuration.get_default_mapping(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/scim-configuration/default-mapping", None, 1)


def test_connections_scimConfiguration_get_default_mapping_throws_not_found_error() -> None:
    """Test getDefaultMapping endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.scim_configuration.get_default_mapping.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.scim_configuration.get_default_mapping(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/scim-configuration/default-mapping", None, 1)
