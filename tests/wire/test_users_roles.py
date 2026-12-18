import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_users_roles_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "users.roles.list_.0"
    client = get_client(test_id)
    client.users.roles.list(
        id="id",
        per_page=1,
        page=1,
        include_totals=True,
    )
    verify_request_count(test_id, "GET", "/users/id/roles", {"per_page": "1", "page": "1", "include_totals": "true"}, 1)


def test_users_roles_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.roles.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.roles.list(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/roles", None, 1)


def test_users_roles_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.roles.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.roles.list(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/roles", None, 1)


def test_users_roles_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.roles.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.roles.list(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/roles", None, 1)


def test_users_roles_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.roles.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.roles.list(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/roles", None, 1)


def test_users_roles_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.roles.list_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.roles.list(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/roles", None, 1)


def test_users_roles_assign() -> None:
    """Test assign endpoint with WireMock"""
    test_id = "users.roles.assign.0"
    client = get_client(test_id)
    client.users.roles.assign(
        id="id",
        roles=["roles"],
    )
    verify_request_count(test_id, "POST", "/users/id/roles", None, 1)


def test_users_roles_assign_throws_bad_request_error() -> None:
    """Test assign endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.roles.assign.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.roles.assign(
            id="id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/roles", None, 1)


def test_users_roles_assign_throws_unauthorized_error() -> None:
    """Test assign endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.roles.assign.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.roles.assign(
            id="id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/roles", None, 1)


def test_users_roles_assign_throws_forbidden_error() -> None:
    """Test assign endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.roles.assign.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.roles.assign(
            id="id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/roles", None, 1)


def test_users_roles_assign_throws_not_found_error() -> None:
    """Test assign endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.roles.assign.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.roles.assign(
            id="id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/roles", None, 1)


def test_users_roles_assign_throws_too_many_requests_error() -> None:
    """Test assign endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.roles.assign.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.roles.assign(
            id="id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/roles", None, 1)


def test_users_roles_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "users.roles.delete.0"
    client = get_client(test_id)
    client.users.roles.delete(
        id="id",
        roles=["roles"],
    )
    verify_request_count(test_id, "DELETE", "/users/id/roles", None, 1)


def test_users_roles_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.roles.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.roles.delete(
            id="id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/roles", None, 1)


def test_users_roles_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.roles.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.roles.delete(
            id="id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/roles", None, 1)


def test_users_roles_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.roles.delete.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.roles.delete(
            id="id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/roles", None, 1)


def test_users_roles_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.roles.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.roles.delete(
            id="id",
            roles=["roles", "roles"],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/roles", None, 1)
