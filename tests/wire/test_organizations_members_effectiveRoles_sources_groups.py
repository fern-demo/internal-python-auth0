import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_organizations_members_effectiveRoles_sources_groups_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "organizations.members.effective_roles.sources.groups.list_.0"
    client = get_client(test_id)
    client.organizations.members.effective_roles.sources.groups.list(
        id="id",
        user_id="user_id",
        from_="from",
        take=1,
        role_id="role_id",
    )
    verify_request_count(
        test_id,
        "GET",
        "/organizations/id/members/user_id/effective-roles/sources/groups",
        {"from": "from", "take": "1", "role_id": "role_id"},
        1,
    )


def test_organizations_members_effectiveRoles_sources_groups_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.members.effective_roles.sources.groups.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.members.effective_roles.sources.groups.list(
            id="id",
            user_id="user_id",
            role_id="role_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/organizations/id/members/user_id/effective-roles/sources/groups", {"role_id": "role_id"}, 1
    )


def test_organizations_members_effectiveRoles_sources_groups_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.members.effective_roles.sources.groups.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.members.effective_roles.sources.groups.list(
            id="id",
            user_id="user_id",
            role_id="role_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/organizations/id/members/user_id/effective-roles/sources/groups", {"role_id": "role_id"}, 1
    )


def test_organizations_members_effectiveRoles_sources_groups_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.members.effective_roles.sources.groups.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.members.effective_roles.sources.groups.list(
            id="id",
            user_id="user_id",
            role_id="role_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/organizations/id/members/user_id/effective-roles/sources/groups", {"role_id": "role_id"}, 1
    )


def test_organizations_members_effectiveRoles_sources_groups_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.members.effective_roles.sources.groups.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.members.effective_roles.sources.groups.list(
            id="id",
            user_id="user_id",
            role_id="role_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/organizations/id/members/user_id/effective-roles/sources/groups", {"role_id": "role_id"}, 1
    )


def test_organizations_members_effectiveRoles_sources_groups_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.members.effective_roles.sources.groups.list_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.members.effective_roles.sources.groups.list(
            id="id",
            user_id="user_id",
            role_id="role_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/organizations/id/members/user_id/effective-roles/sources/groups", {"role_id": "role_id"}, 1
    )
