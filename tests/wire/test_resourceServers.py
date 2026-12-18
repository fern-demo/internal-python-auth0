import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    GatewayTimeoutError,
    InternalServerError,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_resourceServers_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "resource_servers.list_.0"
    client = get_client(test_id)
    client.resource_servers.list(
        identifiers=["identifiers"],
        page=1,
        per_page=1,
        include_totals=True,
        include_fields=True,
    )
    verify_request_count(
        test_id,
        "GET",
        "/resource-servers",
        {
            "identifiers": "identifiers",
            "page": "1",
            "per_page": "1",
            "include_totals": "true",
            "include_fields": "true",
        },
        1,
    )


def test_resourceServers_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "resource_servers.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.resource_servers.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/resource-servers", None, 1)


def test_resourceServers_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "resource_servers.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.resource_servers.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/resource-servers", None, 1)


def test_resourceServers_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "resource_servers.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.resource_servers.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/resource-servers", None, 1)


def test_resourceServers_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "resource_servers.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.resource_servers.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/resource-servers", None, 1)


def test_resourceServers_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "resource_servers.create.0"
    client = get_client(test_id)
    client.resource_servers.create(
        identifier="identifier",
    )
    verify_request_count(test_id, "POST", "/resource-servers", None, 1)


def test_resourceServers_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "resource_servers.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.resource_servers.create(
            identifier="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/resource-servers", None, 1)


def test_resourceServers_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "resource_servers.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.resource_servers.create(
            identifier="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/resource-servers", None, 1)


def test_resourceServers_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "resource_servers.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.resource_servers.create(
            identifier="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/resource-servers", None, 1)


def test_resourceServers_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "resource_servers.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.resource_servers.create(
            identifier="x",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/resource-servers", None, 1)


def test_resourceServers_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "resource_servers.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.resource_servers.create(
            identifier="x",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/resource-servers", None, 1)


def test_resourceServers_search() -> None:
    """Test search endpoint with WireMock"""
    test_id = "resource_servers.search.0"
    client = get_client(test_id)
    client.resource_servers.search(
        q="q",
        parser="scim",
        fields="fields",
        include_fields=True,
        take=1,
        from_="from",
        sort="identifier",
    )
    verify_request_count(
        test_id,
        "GET",
        "/resource-servers/search",
        {
            "q": "q",
            "parser": "scim",
            "fields": "fields",
            "include_fields": "true",
            "take": "1",
            "from": "from",
            "sort": "identifier",
        },
        1,
    )


def test_resourceServers_search_throws_bad_request_error() -> None:
    """Test search endpoint error response (BadRequestError) with WireMock"""
    test_id = "resource_servers.search.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.resource_servers.search()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/resource-servers/search", None, 1)


def test_resourceServers_search_throws_unauthorized_error() -> None:
    """Test search endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "resource_servers.search.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.resource_servers.search()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/resource-servers/search", None, 1)


def test_resourceServers_search_throws_forbidden_error() -> None:
    """Test search endpoint error response (ForbiddenError) with WireMock"""
    test_id = "resource_servers.search.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.resource_servers.search()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/resource-servers/search", None, 1)


def test_resourceServers_search_throws_not_found_error() -> None:
    """Test search endpoint error response (NotFoundError) with WireMock"""
    test_id = "resource_servers.search.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.resource_servers.search()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/resource-servers/search", None, 1)


def test_resourceServers_search_throws_too_many_requests_error() -> None:
    """Test search endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "resource_servers.search.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.resource_servers.search()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/resource-servers/search", None, 1)


def test_resourceServers_search_throws_internal_server_error() -> None:
    """Test search endpoint error response (InternalServerError) with WireMock"""
    test_id = "resource_servers.search.6"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.resource_servers.search()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/resource-servers/search", None, 1)


def test_resourceServers_search_throws_gateway_timeout_error() -> None:
    """Test search endpoint error response (GatewayTimeoutError) with WireMock"""
    test_id = "resource_servers.search.7"
    client = get_client(test_id)
    with pytest.raises(GatewayTimeoutError) as exc_info:
        client.resource_servers.search()
    assert exc_info.value.status_code == 504
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/resource-servers/search", None, 1)


def test_resourceServers_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "resource_servers.get.0"
    client = get_client(test_id)
    client.resource_servers.get(
        id="id",
        include_fields=True,
    )
    verify_request_count(test_id, "GET", "/resource-servers/id", {"include_fields": "true"}, 1)


def test_resourceServers_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "resource_servers.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.resource_servers.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/resource-servers/id", None, 1)


def test_resourceServers_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "resource_servers.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.resource_servers.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/resource-servers/id", None, 1)


def test_resourceServers_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "resource_servers.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.resource_servers.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/resource-servers/id", None, 1)


def test_resourceServers_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "resource_servers.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.resource_servers.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/resource-servers/id", None, 1)


def test_resourceServers_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "resource_servers.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.resource_servers.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/resource-servers/id", None, 1)


def test_resourceServers_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "resource_servers.delete.0"
    client = get_client(test_id)
    client.resource_servers.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/resource-servers/id", None, 1)


def test_resourceServers_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "resource_servers.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.resource_servers.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/resource-servers/id", None, 1)


def test_resourceServers_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "resource_servers.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.resource_servers.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/resource-servers/id", None, 1)


def test_resourceServers_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "resource_servers.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.resource_servers.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/resource-servers/id", None, 1)


def test_resourceServers_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "resource_servers.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.resource_servers.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/resource-servers/id", None, 1)


def test_resourceServers_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "resource_servers.update.0"
    client = get_client(test_id)
    client.resource_servers.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/resource-servers/id", None, 1)


def test_resourceServers_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "resource_servers.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.resource_servers.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/resource-servers/id", None, 1)


def test_resourceServers_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "resource_servers.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.resource_servers.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/resource-servers/id", None, 1)


def test_resourceServers_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "resource_servers.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.resource_servers.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/resource-servers/id", None, 1)


def test_resourceServers_update_throws_conflict_error() -> None:
    """Test update endpoint error response (ConflictError) with WireMock"""
    test_id = "resource_servers.update.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.resource_servers.update(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/resource-servers/id", None, 1)


def test_resourceServers_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "resource_servers.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.resource_servers.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/resource-servers/id", None, 1)
