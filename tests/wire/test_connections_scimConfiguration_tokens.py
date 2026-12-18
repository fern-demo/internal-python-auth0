import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ConflictError, NotFoundError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_connections_scimConfiguration_tokens_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "connections.scim_configuration.tokens.get.0"
    client = get_client(test_id)
    client.connections.scim_configuration.tokens.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/connections/id/scim-configuration/tokens", None, 1)


def test_connections_scimConfiguration_tokens_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.scim_configuration.tokens.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.scim_configuration.tokens.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/scim-configuration/tokens", None, 1)


def test_connections_scimConfiguration_tokens_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.scim_configuration.tokens.get.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.scim_configuration.tokens.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/scim-configuration/tokens", None, 1)


def test_connections_scimConfiguration_tokens_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "connections.scim_configuration.tokens.create.0"
    client = get_client(test_id)
    client.connections.scim_configuration.tokens.create(
        id="id",
    )
    verify_request_count(test_id, "POST", "/connections/id/scim-configuration/tokens", None, 1)


def test_connections_scimConfiguration_tokens_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.scim_configuration.tokens.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.scim_configuration.tokens.create(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/scim-configuration/tokens", None, 1)


def test_connections_scimConfiguration_tokens_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.scim_configuration.tokens.create.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.scim_configuration.tokens.create(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/scim-configuration/tokens", None, 1)


def test_connections_scimConfiguration_tokens_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "connections.scim_configuration.tokens.create.3"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.connections.scim_configuration.tokens.create(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/scim-configuration/tokens", None, 1)


def test_connections_scimConfiguration_tokens_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "connections.scim_configuration.tokens.delete.0"
    client = get_client(test_id)
    client.connections.scim_configuration.tokens.delete(
        id="id",
        token_id="tokenId",
    )
    verify_request_count(test_id, "DELETE", "/connections/id/scim-configuration/tokens/tokenId", None, 1)


def test_connections_scimConfiguration_tokens_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.scim_configuration.tokens.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.scim_configuration.tokens.delete(
            id="id",
            token_id="tokenId",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/scim-configuration/tokens/tokenId", None, 1)


def test_connections_scimConfiguration_tokens_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.scim_configuration.tokens.delete.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.scim_configuration.tokens.delete(
            id="id",
            token_id="tokenId",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/scim-configuration/tokens/tokenId", None, 1)
