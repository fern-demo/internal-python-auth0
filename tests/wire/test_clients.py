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


def test_clients_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "clients.list_.0"
    client = get_client(test_id)
    client.clients.list(
        fields="fields",
        include_fields=True,
        page=1,
        per_page=1,
        include_totals=True,
        is_global=True,
        is_first_party=True,
        app_type="app_type",
        external_client_id="external_client_id",
        agent_id="agent_id",
        q="q",
    )
    verify_request_count(
        test_id,
        "GET",
        "/clients",
        {
            "fields": "fields",
            "include_fields": "true",
            "page": "1",
            "per_page": "1",
            "include_totals": "true",
            "is_global": "true",
            "is_first_party": "true",
            "app_type": "app_type",
            "external_client_id": "external_client_id",
            "agent_id": "agent_id",
            "q": "q",
        },
        1,
    )


def test_clients_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "clients.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.clients.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients", None, 1)


def test_clients_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "clients.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.clients.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients", None, 1)


def test_clients_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "clients.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.clients.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients", None, 1)


def test_clients_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "clients.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.clients.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients", None, 1)


def test_clients_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "clients.create.0"
    client = get_client(test_id)
    client.clients.create(
        name="name",
    )
    verify_request_count(test_id, "POST", "/clients", None, 1)


def test_clients_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "clients.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.clients.create(
            name="name",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients", None, 1)


def test_clients_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "clients.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.clients.create(
            name="name",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients", None, 1)


def test_clients_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "clients.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.clients.create(
            name="name",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients", None, 1)


def test_clients_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "clients.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.clients.create(
            name="name",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients", None, 1)


def test_clients_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "clients.create.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.clients.create(
            name="name",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients", None, 1)


def test_clients_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "clients.create.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.clients.create(
            name="name",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients", None, 1)


def test_clients_preview_cimd_metadata() -> None:
    """Test previewCimdMetadata endpoint with WireMock"""
    test_id = "clients.preview_cimd_metadata.0"
    client = get_client(test_id)
    client.clients.preview_cimd_metadata(
        external_client_id="external_client_id",
    )
    verify_request_count(test_id, "POST", "/clients/cimd/preview", None, 1)


def test_clients_preview_cimd_metadata_throws_bad_request_error() -> None:
    """Test previewCimdMetadata endpoint error response (BadRequestError) with WireMock"""
    test_id = "clients.preview_cimd_metadata.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.clients.preview_cimd_metadata(
            external_client_id="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/cimd/preview", None, 1)


def test_clients_preview_cimd_metadata_throws_unauthorized_error() -> None:
    """Test previewCimdMetadata endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "clients.preview_cimd_metadata.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.clients.preview_cimd_metadata(
            external_client_id="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/cimd/preview", None, 1)


def test_clients_preview_cimd_metadata_throws_forbidden_error() -> None:
    """Test previewCimdMetadata endpoint error response (ForbiddenError) with WireMock"""
    test_id = "clients.preview_cimd_metadata.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.clients.preview_cimd_metadata(
            external_client_id="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/cimd/preview", None, 1)


def test_clients_preview_cimd_metadata_throws_too_many_requests_error() -> None:
    """Test previewCimdMetadata endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "clients.preview_cimd_metadata.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.clients.preview_cimd_metadata(
            external_client_id="x",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/cimd/preview", None, 1)


def test_clients_preview_cimd_metadata_throws_internal_server_error() -> None:
    """Test previewCimdMetadata endpoint error response (InternalServerError) with WireMock"""
    test_id = "clients.preview_cimd_metadata.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.clients.preview_cimd_metadata(
            external_client_id="x",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/cimd/preview", None, 1)


def test_clients_register_cimd_client() -> None:
    """Test registerCimdClient endpoint with WireMock"""
    test_id = "clients.register_cimd_client.0"
    client = get_client(test_id)
    client.clients.register_cimd_client(
        external_client_id="external_client_id",
    )
    verify_request_count(test_id, "POST", "/clients/cimd/register", None, 1)


def test_clients_register_cimd_client_throws_bad_request_error() -> None:
    """Test registerCimdClient endpoint error response (BadRequestError) with WireMock"""
    test_id = "clients.register_cimd_client.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.clients.register_cimd_client(
            external_client_id="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/cimd/register", None, 1)


def test_clients_register_cimd_client_throws_unauthorized_error() -> None:
    """Test registerCimdClient endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "clients.register_cimd_client.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.clients.register_cimd_client(
            external_client_id="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/cimd/register", None, 1)


def test_clients_register_cimd_client_throws_forbidden_error() -> None:
    """Test registerCimdClient endpoint error response (ForbiddenError) with WireMock"""
    test_id = "clients.register_cimd_client.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.clients.register_cimd_client(
            external_client_id="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/cimd/register", None, 1)


def test_clients_register_cimd_client_throws_conflict_error() -> None:
    """Test registerCimdClient endpoint error response (ConflictError) with WireMock"""
    test_id = "clients.register_cimd_client.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.clients.register_cimd_client(
            external_client_id="x",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/cimd/register", None, 1)


def test_clients_register_cimd_client_throws_too_many_requests_error() -> None:
    """Test registerCimdClient endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "clients.register_cimd_client.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.clients.register_cimd_client(
            external_client_id="x",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/cimd/register", None, 1)


def test_clients_register_cimd_client_throws_internal_server_error() -> None:
    """Test registerCimdClient endpoint error response (InternalServerError) with WireMock"""
    test_id = "clients.register_cimd_client.6"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.clients.register_cimd_client(
            external_client_id="x",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/cimd/register", None, 1)


def test_clients_search() -> None:
    """Test search endpoint with WireMock"""
    test_id = "clients.search.0"
    client = get_client(test_id)
    client.clients.search(
        q="q",
        parser="scim",
        fields="fields",
        include_fields=True,
        take=1,
        from_="from",
        sort="name",
    )
    verify_request_count(
        test_id,
        "GET",
        "/clients/search",
        {
            "q": "q",
            "parser": "scim",
            "fields": "fields",
            "include_fields": "true",
            "take": "1",
            "from": "from",
            "sort": "name",
        },
        1,
    )


def test_clients_search_throws_bad_request_error() -> None:
    """Test search endpoint error response (BadRequestError) with WireMock"""
    test_id = "clients.search.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.clients.search()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/search", None, 1)


def test_clients_search_throws_unauthorized_error() -> None:
    """Test search endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "clients.search.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.clients.search()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/search", None, 1)


def test_clients_search_throws_forbidden_error() -> None:
    """Test search endpoint error response (ForbiddenError) with WireMock"""
    test_id = "clients.search.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.clients.search()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/search", None, 1)


def test_clients_search_throws_not_found_error() -> None:
    """Test search endpoint error response (NotFoundError) with WireMock"""
    test_id = "clients.search.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.clients.search()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/search", None, 1)


def test_clients_search_throws_too_many_requests_error() -> None:
    """Test search endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "clients.search.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.clients.search()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/search", None, 1)


def test_clients_search_throws_internal_server_error() -> None:
    """Test search endpoint error response (InternalServerError) with WireMock"""
    test_id = "clients.search.6"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.clients.search()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/search", None, 1)


def test_clients_search_throws_gateway_timeout_error() -> None:
    """Test search endpoint error response (GatewayTimeoutError) with WireMock"""
    test_id = "clients.search.7"
    client = get_client(test_id)
    with pytest.raises(GatewayTimeoutError) as exc_info:
        client.clients.search()
    assert exc_info.value.status_code == 504
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/search", None, 1)


def test_clients_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "clients.get.0"
    client = get_client(test_id)
    client.clients.get(
        id="id",
        fields="fields",
        include_fields=True,
    )
    verify_request_count(test_id, "GET", "/clients/id", {"fields": "fields", "include_fields": "true"}, 1)


def test_clients_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "clients.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.clients.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/id", None, 1)


def test_clients_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "clients.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.clients.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/id", None, 1)


def test_clients_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "clients.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.clients.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/id", None, 1)


def test_clients_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "clients.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.clients.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/id", None, 1)


def test_clients_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "clients.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.clients.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/id", None, 1)


def test_clients_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "clients.delete.0"
    client = get_client(test_id)
    client.clients.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/clients/id", None, 1)


def test_clients_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "clients.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.clients.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/clients/id", None, 1)


def test_clients_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "clients.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.clients.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/clients/id", None, 1)


def test_clients_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "clients.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.clients.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/clients/id", None, 1)


def test_clients_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "clients.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.clients.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/clients/id", None, 1)


def test_clients_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "clients.update.0"
    client = get_client(test_id)
    client.clients.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/clients/id", None, 1)


def test_clients_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "clients.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.clients.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/clients/id", None, 1)


def test_clients_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "clients.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.clients.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/clients/id", None, 1)


def test_clients_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "clients.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.clients.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/clients/id", None, 1)


def test_clients_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "clients.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.clients.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/clients/id", None, 1)


def test_clients_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "clients.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.clients.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/clients/id", None, 1)


def test_clients_rotate_secret() -> None:
    """Test rotateSecret endpoint with WireMock"""
    test_id = "clients.rotate_secret.0"
    client = get_client(test_id)
    client.clients.rotate_secret(
        id="id",
    )
    verify_request_count(test_id, "POST", "/clients/id/rotate-secret", None, 1)


def test_clients_rotate_secret_throws_bad_request_error() -> None:
    """Test rotateSecret endpoint error response (BadRequestError) with WireMock"""
    test_id = "clients.rotate_secret.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.clients.rotate_secret(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/id/rotate-secret", None, 1)


def test_clients_rotate_secret_throws_unauthorized_error() -> None:
    """Test rotateSecret endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "clients.rotate_secret.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.clients.rotate_secret(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/id/rotate-secret", None, 1)


def test_clients_rotate_secret_throws_forbidden_error() -> None:
    """Test rotateSecret endpoint error response (ForbiddenError) with WireMock"""
    test_id = "clients.rotate_secret.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.clients.rotate_secret(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/id/rotate-secret", None, 1)


def test_clients_rotate_secret_throws_not_found_error() -> None:
    """Test rotateSecret endpoint error response (NotFoundError) with WireMock"""
    test_id = "clients.rotate_secret.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.clients.rotate_secret(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/id/rotate-secret", None, 1)


def test_clients_rotate_secret_throws_too_many_requests_error() -> None:
    """Test rotateSecret endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "clients.rotate_secret.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.clients.rotate_secret(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/id/rotate-secret", None, 1)
