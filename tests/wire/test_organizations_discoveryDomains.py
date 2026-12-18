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


def test_organizations_discoveryDomains_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "organizations.discovery_domains.list_.0"
    client = get_client(test_id)
    client.organizations.discovery_domains.list(
        id="id",
        from_="from",
        take=1,
    )
    verify_request_count(test_id, "GET", "/organizations/id/discovery-domains", {"from": "from", "take": "1"}, 1)


def test_organizations_discoveryDomains_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.discovery_domains.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.discovery_domains.list(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/discovery-domains", None, 1)


def test_organizations_discoveryDomains_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.discovery_domains.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.discovery_domains.list(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/discovery-domains", None, 1)


def test_organizations_discoveryDomains_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.discovery_domains.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.discovery_domains.list(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/discovery-domains", None, 1)


def test_organizations_discoveryDomains_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.discovery_domains.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.discovery_domains.list(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/discovery-domains", None, 1)


def test_organizations_discoveryDomains_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.discovery_domains.list_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.discovery_domains.list(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/discovery-domains", None, 1)


def test_organizations_discoveryDomains_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "organizations.discovery_domains.create.0"
    client = get_client(test_id)
    client.organizations.discovery_domains.create(
        id="id",
        domain="domain",
    )
    verify_request_count(test_id, "POST", "/organizations/id/discovery-domains", None, 1)


def test_organizations_discoveryDomains_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.discovery_domains.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.discovery_domains.create(
            id="id",
            domain="foo",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/discovery-domains", None, 1)


def test_organizations_discoveryDomains_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.discovery_domains.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.discovery_domains.create(
            id="id",
            domain="foo",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/discovery-domains", None, 1)


def test_organizations_discoveryDomains_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.discovery_domains.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.discovery_domains.create(
            id="id",
            domain="foo",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/discovery-domains", None, 1)


def test_organizations_discoveryDomains_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.discovery_domains.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.discovery_domains.create(
            id="id",
            domain="foo",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/discovery-domains", None, 1)


def test_organizations_discoveryDomains_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "organizations.discovery_domains.create.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.organizations.discovery_domains.create(
            id="id",
            domain="foo",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/discovery-domains", None, 1)


def test_organizations_discoveryDomains_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.discovery_domains.create.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.discovery_domains.create(
            id="id",
            domain="foo",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/discovery-domains", None, 1)


def test_organizations_discoveryDomains_get_by_name() -> None:
    """Test getByName endpoint with WireMock"""
    test_id = "organizations.discovery_domains.get_by_name.0"
    client = get_client(test_id)
    client.organizations.discovery_domains.get_by_name(
        id="id",
        discovery_domain="discovery_domain",
    )
    verify_request_count(test_id, "GET", "/organizations/id/discovery-domains/name/discovery_domain", None, 1)


def test_organizations_discoveryDomains_get_by_name_throws_bad_request_error() -> None:
    """Test getByName endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.discovery_domains.get_by_name.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.discovery_domains.get_by_name(
            id="id",
            discovery_domain="discovery_domain",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/discovery-domains/name/discovery_domain", None, 1)


def test_organizations_discoveryDomains_get_by_name_throws_unauthorized_error() -> None:
    """Test getByName endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.discovery_domains.get_by_name.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.discovery_domains.get_by_name(
            id="id",
            discovery_domain="discovery_domain",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/discovery-domains/name/discovery_domain", None, 1)


def test_organizations_discoveryDomains_get_by_name_throws_forbidden_error() -> None:
    """Test getByName endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.discovery_domains.get_by_name.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.discovery_domains.get_by_name(
            id="id",
            discovery_domain="discovery_domain",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/discovery-domains/name/discovery_domain", None, 1)


def test_organizations_discoveryDomains_get_by_name_throws_not_found_error() -> None:
    """Test getByName endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.discovery_domains.get_by_name.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.discovery_domains.get_by_name(
            id="id",
            discovery_domain="discovery_domain",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/discovery-domains/name/discovery_domain", None, 1)


def test_organizations_discoveryDomains_get_by_name_throws_too_many_requests_error() -> None:
    """Test getByName endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.discovery_domains.get_by_name.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.discovery_domains.get_by_name(
            id="id",
            discovery_domain="discovery_domain",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/discovery-domains/name/discovery_domain", None, 1)


def test_organizations_discoveryDomains_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "organizations.discovery_domains.get.0"
    client = get_client(test_id)
    client.organizations.discovery_domains.get(
        id="id",
        discovery_domain_id="discovery_domain_id",
    )
    verify_request_count(test_id, "GET", "/organizations/id/discovery-domains/discovery_domain_id", None, 1)


def test_organizations_discoveryDomains_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.discovery_domains.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.discovery_domains.get(
            id="id",
            discovery_domain_id="discovery_domain_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/discovery-domains/discovery_domain_id", None, 1)


def test_organizations_discoveryDomains_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.discovery_domains.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.discovery_domains.get(
            id="id",
            discovery_domain_id="discovery_domain_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/discovery-domains/discovery_domain_id", None, 1)


def test_organizations_discoveryDomains_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.discovery_domains.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.discovery_domains.get(
            id="id",
            discovery_domain_id="discovery_domain_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/discovery-domains/discovery_domain_id", None, 1)


def test_organizations_discoveryDomains_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.discovery_domains.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.discovery_domains.get(
            id="id",
            discovery_domain_id="discovery_domain_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/discovery-domains/discovery_domain_id", None, 1)


def test_organizations_discoveryDomains_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.discovery_domains.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.discovery_domains.get(
            id="id",
            discovery_domain_id="discovery_domain_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/discovery-domains/discovery_domain_id", None, 1)


def test_organizations_discoveryDomains_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "organizations.discovery_domains.delete.0"
    client = get_client(test_id)
    client.organizations.discovery_domains.delete(
        id="id",
        discovery_domain_id="discovery_domain_id",
    )
    verify_request_count(test_id, "DELETE", "/organizations/id/discovery-domains/discovery_domain_id", None, 1)


def test_organizations_discoveryDomains_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.discovery_domains.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.discovery_domains.delete(
            id="id",
            discovery_domain_id="discovery_domain_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/discovery-domains/discovery_domain_id", None, 1)


def test_organizations_discoveryDomains_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.discovery_domains.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.discovery_domains.delete(
            id="id",
            discovery_domain_id="discovery_domain_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/discovery-domains/discovery_domain_id", None, 1)


def test_organizations_discoveryDomains_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.discovery_domains.delete.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.discovery_domains.delete(
            id="id",
            discovery_domain_id="discovery_domain_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/discovery-domains/discovery_domain_id", None, 1)


def test_organizations_discoveryDomains_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.discovery_domains.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.discovery_domains.delete(
            id="id",
            discovery_domain_id="discovery_domain_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/discovery-domains/discovery_domain_id", None, 1)


def test_organizations_discoveryDomains_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "organizations.discovery_domains.update.0"
    client = get_client(test_id)
    client.organizations.discovery_domains.update(
        id="id",
        discovery_domain_id="discovery_domain_id",
    )
    verify_request_count(test_id, "PATCH", "/organizations/id/discovery-domains/discovery_domain_id", None, 1)


def test_organizations_discoveryDomains_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.discovery_domains.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.discovery_domains.update(
            id="id",
            discovery_domain_id="discovery_domain_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id/discovery-domains/discovery_domain_id", None, 1)


def test_organizations_discoveryDomains_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.discovery_domains.update.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.discovery_domains.update(
            id="id",
            discovery_domain_id="discovery_domain_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id/discovery-domains/discovery_domain_id", None, 1)
