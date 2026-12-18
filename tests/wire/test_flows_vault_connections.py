import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    CreateFlowsVaultConnectionActivecampaignApiKey,
    FlowsVaultConnectioSetupApiKeyWithBaseUrl,
    ForbiddenError,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_flows_vault_connections_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "flows.vault.connections.list_.0"
    client = get_client(test_id)
    client.flows.vault.connections.list(
        page=1,
        per_page=1,
        include_totals=True,
    )
    verify_request_count(
        test_id, "GET", "/flows/vault/connections", {"page": "1", "per_page": "1", "include_totals": "true"}, 1
    )


def test_flows_vault_connections_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "flows.vault.connections.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.flows.vault.connections.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/flows/vault/connections", None, 1)


def test_flows_vault_connections_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "flows.vault.connections.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.flows.vault.connections.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/flows/vault/connections", None, 1)


def test_flows_vault_connections_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "flows.vault.connections.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.flows.vault.connections.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/flows/vault/connections", None, 1)


def test_flows_vault_connections_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "flows.vault.connections.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.flows.vault.connections.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/flows/vault/connections", None, 1)


def test_flows_vault_connections_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "flows.vault.connections.create.0"
    client = get_client(test_id)
    client.flows.vault.connections.create(
        request=CreateFlowsVaultConnectionActivecampaignApiKey(
            name="name",
            app_id="ACTIVECAMPAIGN",
            setup=FlowsVaultConnectioSetupApiKeyWithBaseUrl(
                type="API_KEY",
                api_key="api_key",
                base_url="base_url",
            ),
        ),
    )
    verify_request_count(test_id, "POST", "/flows/vault/connections", None, 1)


def test_flows_vault_connections_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "flows.vault.connections.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.flows.vault.connections.create(
            request=CreateFlowsVaultConnectionActivecampaignApiKey(
                name="x",
                app_id="ACTIVECAMPAIGN",
                setup=FlowsVaultConnectioSetupApiKeyWithBaseUrl(
                    type="API_KEY",
                    api_key="api_key",
                    base_url="base_url",
                ),
            ),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/flows/vault/connections", None, 1)


def test_flows_vault_connections_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "flows.vault.connections.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.flows.vault.connections.create(
            request=CreateFlowsVaultConnectionActivecampaignApiKey(
                name="x",
                app_id="ACTIVECAMPAIGN",
                setup=FlowsVaultConnectioSetupApiKeyWithBaseUrl(
                    type="API_KEY",
                    api_key="api_key",
                    base_url="base_url",
                ),
            ),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/flows/vault/connections", None, 1)


def test_flows_vault_connections_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "flows.vault.connections.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.flows.vault.connections.create(
            request=CreateFlowsVaultConnectionActivecampaignApiKey(
                name="x",
                app_id="ACTIVECAMPAIGN",
                setup=FlowsVaultConnectioSetupApiKeyWithBaseUrl(
                    type="API_KEY",
                    api_key="api_key",
                    base_url="base_url",
                ),
            ),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/flows/vault/connections", None, 1)


def test_flows_vault_connections_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "flows.vault.connections.create.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.flows.vault.connections.create(
            request=CreateFlowsVaultConnectionActivecampaignApiKey(
                name="x",
                app_id="ACTIVECAMPAIGN",
                setup=FlowsVaultConnectioSetupApiKeyWithBaseUrl(
                    type="API_KEY",
                    api_key="api_key",
                    base_url="base_url",
                ),
            ),
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/flows/vault/connections", None, 1)


def test_flows_vault_connections_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "flows.vault.connections.get.0"
    client = get_client(test_id)
    client.flows.vault.connections.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/flows/vault/connections/id", None, 1)


def test_flows_vault_connections_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "flows.vault.connections.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.flows.vault.connections.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/flows/vault/connections/id", None, 1)


def test_flows_vault_connections_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "flows.vault.connections.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.flows.vault.connections.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/flows/vault/connections/id", None, 1)


def test_flows_vault_connections_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "flows.vault.connections.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.flows.vault.connections.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/flows/vault/connections/id", None, 1)


def test_flows_vault_connections_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "flows.vault.connections.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.flows.vault.connections.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/flows/vault/connections/id", None, 1)


def test_flows_vault_connections_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "flows.vault.connections.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.flows.vault.connections.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/flows/vault/connections/id", None, 1)


def test_flows_vault_connections_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "flows.vault.connections.delete.0"
    client = get_client(test_id)
    client.flows.vault.connections.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/flows/vault/connections/id", None, 1)


def test_flows_vault_connections_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "flows.vault.connections.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.flows.vault.connections.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/flows/vault/connections/id", None, 1)


def test_flows_vault_connections_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "flows.vault.connections.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.flows.vault.connections.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/flows/vault/connections/id", None, 1)


def test_flows_vault_connections_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "flows.vault.connections.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.flows.vault.connections.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/flows/vault/connections/id", None, 1)


def test_flows_vault_connections_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "flows.vault.connections.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.flows.vault.connections.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/flows/vault/connections/id", None, 1)


def test_flows_vault_connections_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "flows.vault.connections.update.0"
    client = get_client(test_id)
    client.flows.vault.connections.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/flows/vault/connections/id", None, 1)


def test_flows_vault_connections_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "flows.vault.connections.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.flows.vault.connections.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/flows/vault/connections/id", None, 1)


def test_flows_vault_connections_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "flows.vault.connections.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.flows.vault.connections.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/flows/vault/connections/id", None, 1)


def test_flows_vault_connections_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "flows.vault.connections.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.flows.vault.connections.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/flows/vault/connections/id", None, 1)


def test_flows_vault_connections_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "flows.vault.connections.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.flows.vault.connections.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/flows/vault/connections/id", None, 1)


def test_flows_vault_connections_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "flows.vault.connections.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.flows.vault.connections.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/flows/vault/connections/id", None, 1)
