import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_users_effectivePermissions_sources_roles_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "users.effective_permissions.sources.roles.list_.0"
    client = get_client(test_id)
    client.users.effective_permissions.sources.roles.list(
        id="id",
        from_="from",
        take=1,
        resource_server_identifier="resource_server_identifier",
        permission_name="permission_name",
    )
    verify_request_count(
        test_id,
        "GET",
        "/users/id/effective-permissions/sources/effective-roles",
        {
            "from": "from",
            "take": "1",
            "resource_server_identifier": "resource_server_identifier",
            "permission_name": "permission_name",
        },
        1,
    )


def test_users_effectivePermissions_sources_roles_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.effective_permissions.sources.roles.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.effective_permissions.sources.roles.list(
            id="id",
            resource_server_identifier="x",
            permission_name="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/users/id/effective-permissions/sources/effective-roles",
        {"resource_server_identifier": "x", "permission_name": "x"},
        1,
    )


def test_users_effectivePermissions_sources_roles_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.effective_permissions.sources.roles.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.effective_permissions.sources.roles.list(
            id="id",
            resource_server_identifier="x",
            permission_name="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/users/id/effective-permissions/sources/effective-roles",
        {"resource_server_identifier": "x", "permission_name": "x"},
        1,
    )


def test_users_effectivePermissions_sources_roles_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.effective_permissions.sources.roles.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.effective_permissions.sources.roles.list(
            id="id",
            resource_server_identifier="x",
            permission_name="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/users/id/effective-permissions/sources/effective-roles",
        {"resource_server_identifier": "x", "permission_name": "x"},
        1,
    )


def test_users_effectivePermissions_sources_roles_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.effective_permissions.sources.roles.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.effective_permissions.sources.roles.list(
            id="id",
            resource_server_identifier="x",
            permission_name="x",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/users/id/effective-permissions/sources/effective-roles",
        {"resource_server_identifier": "x", "permission_name": "x"},
        1,
    )


def test_users_effectivePermissions_sources_roles_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.effective_permissions.sources.roles.list_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.effective_permissions.sources.roles.list(
            id="id",
            resource_server_identifier="x",
            permission_name="x",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/users/id/effective-permissions/sources/effective-roles",
        {"resource_server_identifier": "x", "permission_name": "x"},
        1,
    )
