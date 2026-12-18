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


def test_clientGrants_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "client_grants.list_.0"
    client = get_client(test_id)
    client.client_grants.list(
        include_totals=True,
        from_="from",
        take=1,
        audience="audience",
        client_id="client_id",
        allow_any_organization=True,
        subject_type="client",
        default_for="third_party_clients",
    )
    verify_request_count(
        test_id,
        "GET",
        "/client-grants",
        {
            "include_totals": "true",
            "from": "from",
            "take": "1",
            "audience": "audience",
            "client_id": "client_id",
            "allow_any_organization": "true",
            "subject_type": "client",
            "default_for": "third_party_clients",
        },
        1,
    )


def test_clientGrants_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "client_grants.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.client_grants.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-grants", None, 1)


def test_clientGrants_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "client_grants.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.client_grants.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-grants", None, 1)


def test_clientGrants_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "client_grants.list_.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.client_grants.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-grants", None, 1)


def test_clientGrants_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "client_grants.create.0"
    client = get_client(test_id)
    client.client_grants.create(
        audience="audience",
    )
    verify_request_count(test_id, "POST", "/client-grants", None, 1)


def test_clientGrants_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "client_grants.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.client_grants.create(
            audience="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/client-grants", None, 1)


def test_clientGrants_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "client_grants.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.client_grants.create(
            audience="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/client-grants", None, 1)


def test_clientGrants_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "client_grants.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.client_grants.create(
            audience="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/client-grants", None, 1)


def test_clientGrants_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "client_grants.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.client_grants.create(
            audience="x",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/client-grants", None, 1)


def test_clientGrants_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "client_grants.create.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.client_grants.create(
            audience="x",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/client-grants", None, 1)


def test_clientGrants_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "client_grants.create.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.client_grants.create(
            audience="x",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/client-grants", None, 1)


def test_clientGrants_search() -> None:
    """Test search endpoint with WireMock"""
    test_id = "client_grants.search.0"
    client = get_client(test_id)
    client.client_grants.search(
        q="q",
        parser="scim",
        fields="fields",
        include_fields=True,
        take=1,
        from_="from",
        sort="audience",
    )
    verify_request_count(
        test_id,
        "GET",
        "/client-grants/search",
        {
            "q": "q",
            "parser": "scim",
            "fields": "fields",
            "include_fields": "true",
            "take": "1",
            "from": "from",
            "sort": "audience",
        },
        1,
    )


def test_clientGrants_search_throws_bad_request_error() -> None:
    """Test search endpoint error response (BadRequestError) with WireMock"""
    test_id = "client_grants.search.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.client_grants.search()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-grants/search", None, 1)


def test_clientGrants_search_throws_unauthorized_error() -> None:
    """Test search endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "client_grants.search.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.client_grants.search()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-grants/search", None, 1)


def test_clientGrants_search_throws_forbidden_error() -> None:
    """Test search endpoint error response (ForbiddenError) with WireMock"""
    test_id = "client_grants.search.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.client_grants.search()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-grants/search", None, 1)


def test_clientGrants_search_throws_not_found_error() -> None:
    """Test search endpoint error response (NotFoundError) with WireMock"""
    test_id = "client_grants.search.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.client_grants.search()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-grants/search", None, 1)


def test_clientGrants_search_throws_too_many_requests_error() -> None:
    """Test search endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "client_grants.search.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.client_grants.search()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-grants/search", None, 1)


def test_clientGrants_search_throws_internal_server_error() -> None:
    """Test search endpoint error response (InternalServerError) with WireMock"""
    test_id = "client_grants.search.6"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.client_grants.search()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-grants/search", None, 1)


def test_clientGrants_search_throws_gateway_timeout_error() -> None:
    """Test search endpoint error response (GatewayTimeoutError) with WireMock"""
    test_id = "client_grants.search.7"
    client = get_client(test_id)
    with pytest.raises(GatewayTimeoutError) as exc_info:
        client.client_grants.search()
    assert exc_info.value.status_code == 504
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-grants/search", None, 1)


def test_clientGrants_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "client_grants.get.0"
    client = get_client(test_id)
    client.client_grants.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/client-grants/id", None, 1)


def test_clientGrants_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "client_grants.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.client_grants.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-grants/id", None, 1)


def test_clientGrants_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "client_grants.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.client_grants.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-grants/id", None, 1)


def test_clientGrants_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "client_grants.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.client_grants.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-grants/id", None, 1)


def test_clientGrants_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "client_grants.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.client_grants.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-grants/id", None, 1)


def test_clientGrants_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "client_grants.delete.0"
    client = get_client(test_id)
    client.client_grants.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/client-grants/id", None, 1)


def test_clientGrants_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "client_grants.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.client_grants.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/client-grants/id", None, 1)


def test_clientGrants_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "client_grants.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.client_grants.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/client-grants/id", None, 1)


def test_clientGrants_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "client_grants.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.client_grants.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/client-grants/id", None, 1)


def test_clientGrants_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "client_grants.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.client_grants.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/client-grants/id", None, 1)


def test_clientGrants_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "client_grants.update.0"
    client = get_client(test_id)
    client.client_grants.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/client-grants/id", None, 1)


def test_clientGrants_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "client_grants.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.client_grants.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/client-grants/id", None, 1)


def test_clientGrants_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "client_grants.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.client_grants.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/client-grants/id", None, 1)


def test_clientGrants_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "client_grants.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.client_grants.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/client-grants/id", None, 1)


def test_clientGrants_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "client_grants.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.client_grants.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/client-grants/id", None, 1)


def test_clientGrants_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "client_grants.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.client_grants.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/client-grants/id", None, 1)
