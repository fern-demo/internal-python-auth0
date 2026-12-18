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


def test_organizations_groups_roles_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "organizations.groups.roles.list_.0"
    client = get_client(test_id)
    client.organizations.groups.roles.list(
        organization_id="organization_id",
        group_id="group_id",
        from_="from",
        take=1,
    )
    verify_request_count(
        test_id, "GET", "/organizations/organization_id/groups/group_id/roles", {"from": "from", "take": "1"}, 1
    )


def test_organizations_groups_roles_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.groups.roles.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.groups.roles.list(
            organization_id="organization_id",
            group_id="group_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/organization_id/groups/group_id/roles", None, 1)


def test_organizations_groups_roles_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.groups.roles.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.groups.roles.list(
            organization_id="organization_id",
            group_id="group_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/organization_id/groups/group_id/roles", None, 1)


def test_organizations_groups_roles_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.groups.roles.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.groups.roles.list(
            organization_id="organization_id",
            group_id="group_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/organization_id/groups/group_id/roles", None, 1)


def test_organizations_groups_roles_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.groups.roles.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.groups.roles.list(
            organization_id="organization_id",
            group_id="group_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/organization_id/groups/group_id/roles", None, 1)


def test_organizations_groups_roles_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.groups.roles.list_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.groups.roles.list(
            organization_id="organization_id",
            group_id="group_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/organization_id/groups/group_id/roles", None, 1)


def test_organizations_groups_roles_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "organizations.groups.roles.create.0"
    client = get_client(test_id)
    client.organizations.groups.roles.create(
        organization_id="organization_id",
        group_id="group_id",
        roles=["roles"],
    )
    verify_request_count(test_id, "POST", "/organizations/organization_id/groups/group_id/roles", None, 1)


def test_organizations_groups_roles_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.groups.roles.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.groups.roles.create(
            organization_id="organization_id",
            group_id="group_id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/organization_id/groups/group_id/roles", None, 1)


def test_organizations_groups_roles_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.groups.roles.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.groups.roles.create(
            organization_id="organization_id",
            group_id="group_id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/organization_id/groups/group_id/roles", None, 1)


def test_organizations_groups_roles_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.groups.roles.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.groups.roles.create(
            organization_id="organization_id",
            group_id="group_id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/organization_id/groups/group_id/roles", None, 1)


def test_organizations_groups_roles_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.groups.roles.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.groups.roles.create(
            organization_id="organization_id",
            group_id="group_id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/organization_id/groups/group_id/roles", None, 1)


def test_organizations_groups_roles_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "organizations.groups.roles.create.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.organizations.groups.roles.create(
            organization_id="organization_id",
            group_id="group_id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/organization_id/groups/group_id/roles", None, 1)


def test_organizations_groups_roles_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.groups.roles.create.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.groups.roles.create(
            organization_id="organization_id",
            group_id="group_id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/organization_id/groups/group_id/roles", None, 1)


def test_organizations_groups_roles_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "organizations.groups.roles.delete.0"
    client = get_client(test_id)
    client.organizations.groups.roles.delete(
        organization_id="organization_id",
        group_id="group_id",
        roles=["roles"],
    )
    verify_request_count(test_id, "DELETE", "/organizations/organization_id/groups/group_id/roles", None, 1)


def test_organizations_groups_roles_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.groups.roles.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.groups.roles.delete(
            organization_id="organization_id",
            group_id="group_id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/organization_id/groups/group_id/roles", None, 1)


def test_organizations_groups_roles_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.groups.roles.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.groups.roles.delete(
            organization_id="organization_id",
            group_id="group_id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/organization_id/groups/group_id/roles", None, 1)


def test_organizations_groups_roles_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.groups.roles.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.groups.roles.delete(
            organization_id="organization_id",
            group_id="group_id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/organization_id/groups/group_id/roles", None, 1)


def test_organizations_groups_roles_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.groups.roles.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.groups.roles.delete(
            organization_id="organization_id",
            group_id="group_id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/organization_id/groups/group_id/roles", None, 1)


def test_organizations_groups_roles_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.groups.roles.delete.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.groups.roles.delete(
            organization_id="organization_id",
            group_id="group_id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/organization_id/groups/group_id/roles", None, 1)
