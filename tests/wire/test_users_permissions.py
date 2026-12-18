import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ForbiddenError,
    NotFoundError,
    PermissionRequestPayload,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_users_permissions_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "users.permissions.list_.0"
    client = get_client(test_id)
    client.users.permissions.list(
        id="id",
        per_page=1,
        page=1,
        include_totals=True,
    )
    verify_request_count(
        test_id, "GET", "/users/id/permissions", {"per_page": "1", "page": "1", "include_totals": "true"}, 1
    )


def test_users_permissions_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.permissions.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.permissions.list(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/permissions", None, 1)


def test_users_permissions_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.permissions.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.permissions.list(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/permissions", None, 1)


def test_users_permissions_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.permissions.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.permissions.list(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/permissions", None, 1)


def test_users_permissions_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.permissions.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.permissions.list(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/permissions", None, 1)


def test_users_permissions_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.permissions.list_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.permissions.list(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/permissions", None, 1)


def test_users_permissions_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "users.permissions.create.0"
    client = get_client(test_id)
    client.users.permissions.create(
        id="id",
        permissions=[
            PermissionRequestPayload(
                resource_server_identifier="resource_server_identifier",
                permission_name="permission_name",
            )
        ],
    )
    verify_request_count(test_id, "POST", "/users/id/permissions", None, 1)


def test_users_permissions_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.permissions.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.permissions.create(
            id="id",
            permissions=[
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/permissions", None, 1)


def test_users_permissions_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.permissions.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.permissions.create(
            id="id",
            permissions=[
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
            ],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/permissions", None, 1)


def test_users_permissions_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.permissions.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.permissions.create(
            id="id",
            permissions=[
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
            ],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/permissions", None, 1)


def test_users_permissions_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.permissions.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.permissions.create(
            id="id",
            permissions=[
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
            ],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/permissions", None, 1)


def test_users_permissions_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.permissions.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.permissions.create(
            id="id",
            permissions=[
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
            ],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/permissions", None, 1)


def test_users_permissions_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "users.permissions.delete.0"
    client = get_client(test_id)
    client.users.permissions.delete(
        id="id",
        permissions=[
            PermissionRequestPayload(
                resource_server_identifier="resource_server_identifier",
                permission_name="permission_name",
            )
        ],
    )
    verify_request_count(test_id, "DELETE", "/users/id/permissions", None, 1)


def test_users_permissions_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.permissions.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.permissions.delete(
            id="id",
            permissions=[
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/permissions", None, 1)


def test_users_permissions_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.permissions.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.permissions.delete(
            id="id",
            permissions=[
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
            ],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/permissions", None, 1)


def test_users_permissions_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.permissions.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.permissions.delete(
            id="id",
            permissions=[
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
            ],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/permissions", None, 1)


def test_users_permissions_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.permissions.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.permissions.delete(
            id="id",
            permissions=[
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
            ],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/permissions", None, 1)


def test_users_permissions_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.permissions.delete.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.permissions.delete(
            id="id",
            permissions=[
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
                PermissionRequestPayload(
                    resource_server_identifier="resource_server_identifier",
                    permission_name="permission_name",
                ),
            ],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/permissions", None, 1)
