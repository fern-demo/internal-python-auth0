from .conftest import get_client, verify_request_count

from auth0 import ConnectionOptionsAd, CreateConnectionRequestContent_Ad, UpdateConnectionRequestContentAd


def test_connections_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "connections.list_.0"
    client = get_client(test_id)
    client.connections.list(
        from_="from",
        take=1,
        strategy=["ad"],
        name="name",
        fields="fields",
        include_fields=True,
    )
    verify_request_count(
        test_id,
        "GET",
        "/connections",
        {"from": "from", "take": "1", "strategy": "ad", "name": "name", "fields": "fields", "include_fields": "true"},
        1,
    )


def test_connections_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "connections.create.0"
    client = get_client(test_id)
    client.connections.create(
        request=CreateConnectionRequestContent_Ad(
            display_name="Corporate Active Directory",
            enabled_clients=["AaiyAPdpYdesoKnqjj8HJqRn4T5titww"],
            is_domain_connection=True,
            metadata={"environment": "production", "managed_by": "identity-team"},
            name="corp-active-directory",
            options=ConnectionOptionsAd(
                non_persistent_attrs=["ethnicity", "gender"],
                agent_ip="10.0.0.42",
                agent_mode=False,
                agent_version="4.3.0",
                brute_force_protection=True,
                disable_cache=False,
                domain_aliases=["example.com", "corp.example.com"],
                ips=["10.0.0.0/24"],
                kerberos=True,
                set_user_root_attributes="on_each_login",
                tenant_domain="corp.example.com",
            ),
        ),
    )
    verify_request_count(test_id, "POST", "/connections", None, 1)


def test_connections_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "connections.get.0"
    client = get_client(test_id)
    client.connections.get(
        id="id",
        fields="fields",
        include_fields=True,
    )
    verify_request_count(test_id, "GET", "/connections/id", {"fields": "fields", "include_fields": "true"}, 1)


def test_connections_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "connections.delete.0"
    client = get_client(test_id)
    client.connections.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/connections/id", None, 1)


def test_connections_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "connections.update.0"
    client = get_client(test_id)
    client.connections.update(
        id="id",
        request=UpdateConnectionRequestContentAd(),
    )
    verify_request_count(test_id, "PATCH", "/connections/id", None, 1)


def test_connections_check_status() -> None:
    """Test checkStatus endpoint with WireMock"""
    test_id = "connections.check_status.0"
    client = get_client(test_id)
    client.connections.check_status(
        id="id",
    )
    verify_request_count(test_id, "GET", "/connections/id/status", None, 1)
