import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    GatewayTimeoutError,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_organizations_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "organizations.list_.0"
    client = get_client(test_id)
    client.organizations.list(
        include_totals=True,
        from_="from",
        take=1,
        sort="sort",
        include_client_association_for="include_client_association_for",
    )
    verify_request_count(
        test_id,
        "GET",
        "/organizations",
        {
            "include_totals": "true",
            "from": "from",
            "take": "1",
            "sort": "sort",
            "include_client_association_for": "include_client_association_for",
        },
        1,
    )


def test_organizations_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations", None, 1)


def test_organizations_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations", None, 1)


def test_organizations_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations", None, 1)


def test_organizations_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations", None, 1)


def test_organizations_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "organizations.create.0"
    client = get_client(test_id)
    client.organizations.create(
        name="name",
    )
    verify_request_count(test_id, "POST", "/organizations", None, 1)


def test_organizations_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.create(
            name="organization-1",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations", None, 1)


def test_organizations_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.create(
            name="organization-1",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations", None, 1)


def test_organizations_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.create(
            name="organization-1",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations", None, 1)


def test_organizations_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "organizations.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.organizations.create(
            name="organization-1",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations", None, 1)


def test_organizations_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.create(
            name="organization-1",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations", None, 1)


def test_organizations_get_by_name() -> None:
    """Test getByName endpoint with WireMock"""
    test_id = "organizations.get_by_name.0"
    client = get_client(test_id)
    client.organizations.get_by_name(
        name="name",
    )
    verify_request_count(test_id, "GET", "/organizations/name/name", None, 1)


def test_organizations_get_by_name_throws_bad_request_error() -> None:
    """Test getByName endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.get_by_name.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.get_by_name(
            name="name",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/name/name", None, 1)


def test_organizations_get_by_name_throws_unauthorized_error() -> None:
    """Test getByName endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.get_by_name.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.get_by_name(
            name="name",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/name/name", None, 1)


def test_organizations_get_by_name_throws_forbidden_error() -> None:
    """Test getByName endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.get_by_name.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.get_by_name(
            name="name",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/name/name", None, 1)


def test_organizations_get_by_name_throws_not_found_error() -> None:
    """Test getByName endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.get_by_name.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.get_by_name(
            name="name",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/name/name", None, 1)


def test_organizations_get_by_name_throws_too_many_requests_error() -> None:
    """Test getByName endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.get_by_name.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.get_by_name(
            name="name",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/name/name", None, 1)


def test_organizations_search() -> None:
    """Test search endpoint with WireMock"""
    test_id = "organizations.search.0"
    client = get_client(test_id)
    client.organizations.search(
        q="q",
        parser="scim",
        take=1,
        from_="from",
        sort="name",
    )
    verify_request_count(
        test_id,
        "GET",
        "/organizations/search",
        {"q": "q", "parser": "scim", "take": "1", "from": "from", "sort": "name"},
        1,
    )


def test_organizations_search_throws_bad_request_error() -> None:
    """Test search endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.search.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.search()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/search", None, 1)


def test_organizations_search_throws_unauthorized_error() -> None:
    """Test search endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.search.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.search()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/search", None, 1)


def test_organizations_search_throws_forbidden_error() -> None:
    """Test search endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.search.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.search()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/search", None, 1)


def test_organizations_search_throws_too_many_requests_error() -> None:
    """Test search endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.search.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.search()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/search", None, 1)


def test_organizations_search_throws_gateway_timeout_error() -> None:
    """Test search endpoint error response (GatewayTimeoutError) with WireMock"""
    test_id = "organizations.search.5"
    client = get_client(test_id)
    with pytest.raises(GatewayTimeoutError) as exc_info:
        client.organizations.search()
    assert exc_info.value.status_code == 504
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/search", None, 1)


def test_organizations_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "organizations.get.0"
    client = get_client(test_id)
    client.organizations.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/organizations/id", None, 1)


def test_organizations_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id", None, 1)


def test_organizations_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id", None, 1)


def test_organizations_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id", None, 1)


def test_organizations_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id", None, 1)


def test_organizations_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id", None, 1)


def test_organizations_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "organizations.delete.0"
    client = get_client(test_id)
    client.organizations.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/organizations/id", None, 1)


def test_organizations_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id", None, 1)


def test_organizations_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id", None, 1)


def test_organizations_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id", None, 1)


def test_organizations_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.delete(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id", None, 1)


def test_organizations_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.delete.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id", None, 1)


def test_organizations_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "organizations.update.0"
    client = get_client(test_id)
    client.organizations.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/organizations/id", None, 1)


def test_organizations_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id", None, 1)


def test_organizations_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id", None, 1)


def test_organizations_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id", None, 1)


def test_organizations_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.update.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id", None, 1)
