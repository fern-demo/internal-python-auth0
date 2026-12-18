import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_roles_users_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "roles.users.list_.0"
    client = get_client(test_id)
    client.roles.users.list(
        id="id",
        include_totals=True,
        from_="from",
        take=1,
    )
    verify_request_count(test_id, "GET", "/roles/id/users", {"include_totals": "true", "from": "from", "take": "1"}, 1)


def test_roles_users_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "roles.users.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.roles.users.list(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/roles/id/users", None, 1)


def test_roles_users_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "roles.users.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.roles.users.list(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/roles/id/users", None, 1)


def test_roles_users_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "roles.users.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.roles.users.list(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/roles/id/users", None, 1)


def test_roles_users_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "roles.users.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.roles.users.list(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/roles/id/users", None, 1)


def test_roles_users_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "roles.users.list_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.roles.users.list(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/roles/id/users", None, 1)


def test_roles_users_assign() -> None:
    """Test assign endpoint with WireMock"""
    test_id = "roles.users.assign.0"
    client = get_client(test_id)
    client.roles.users.assign(
        id="id",
        users=["users"],
    )
    verify_request_count(test_id, "POST", "/roles/id/users", None, 1)


def test_roles_users_assign_throws_bad_request_error() -> None:
    """Test assign endpoint error response (BadRequestError) with WireMock"""
    test_id = "roles.users.assign.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.roles.users.assign(
            id="id",
            users=["users", "users"],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/roles/id/users", None, 1)


def test_roles_users_assign_throws_unauthorized_error() -> None:
    """Test assign endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "roles.users.assign.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.roles.users.assign(
            id="id",
            users=["users", "users"],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/roles/id/users", None, 1)


def test_roles_users_assign_throws_forbidden_error() -> None:
    """Test assign endpoint error response (ForbiddenError) with WireMock"""
    test_id = "roles.users.assign.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.roles.users.assign(
            id="id",
            users=["users", "users"],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/roles/id/users", None, 1)


def test_roles_users_assign_throws_not_found_error() -> None:
    """Test assign endpoint error response (NotFoundError) with WireMock"""
    test_id = "roles.users.assign.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.roles.users.assign(
            id="id",
            users=["users", "users"],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/roles/id/users", None, 1)


def test_roles_users_assign_throws_too_many_requests_error() -> None:
    """Test assign endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "roles.users.assign.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.roles.users.assign(
            id="id",
            users=["users", "users"],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/roles/id/users", None, 1)
