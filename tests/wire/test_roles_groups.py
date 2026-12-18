import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_roles_groups_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "roles.groups.get.0"
    client = get_client(test_id)
    client.roles.groups.get(
        id="id",
        from_="from",
        take=1,
    )
    verify_request_count(test_id, "GET", "/roles/id/groups", {"from": "from", "take": "1"}, 1)


def test_roles_groups_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "roles.groups.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.roles.groups.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/roles/id/groups", None, 1)


def test_roles_groups_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "roles.groups.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.roles.groups.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/roles/id/groups", None, 1)


def test_roles_groups_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "roles.groups.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.roles.groups.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/roles/id/groups", None, 1)


def test_roles_groups_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "roles.groups.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.roles.groups.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/roles/id/groups", None, 1)


def test_roles_groups_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "roles.groups.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.roles.groups.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/roles/id/groups", None, 1)


def test_roles_groups_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "roles.groups.create.0"
    client = get_client(test_id)
    client.roles.groups.create(
        id="id",
        groups=["groups"],
    )
    verify_request_count(test_id, "POST", "/roles/id/groups", None, 1)


def test_roles_groups_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "roles.groups.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.roles.groups.create(
            id="id",
            groups=["groups", "groups"],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/roles/id/groups", None, 1)


def test_roles_groups_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "roles.groups.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.roles.groups.create(
            id="id",
            groups=["groups", "groups"],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/roles/id/groups", None, 1)


def test_roles_groups_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "roles.groups.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.roles.groups.create(
            id="id",
            groups=["groups", "groups"],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/roles/id/groups", None, 1)


def test_roles_groups_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "roles.groups.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.roles.groups.create(
            id="id",
            groups=["groups", "groups"],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/roles/id/groups", None, 1)


def test_roles_groups_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "roles.groups.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.roles.groups.create(
            id="id",
            groups=["groups", "groups"],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/roles/id/groups", None, 1)


def test_roles_groups_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "roles.groups.delete.0"
    client = get_client(test_id)
    client.roles.groups.delete(
        id="id",
        groups=["groups"],
    )
    verify_request_count(test_id, "DELETE", "/roles/id/groups", None, 1)


def test_roles_groups_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "roles.groups.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.roles.groups.delete(
            id="id",
            groups=["groups", "groups"],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/roles/id/groups", None, 1)


def test_roles_groups_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "roles.groups.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.roles.groups.delete(
            id="id",
            groups=["groups", "groups"],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/roles/id/groups", None, 1)


def test_roles_groups_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "roles.groups.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.roles.groups.delete(
            id="id",
            groups=["groups", "groups"],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/roles/id/groups", None, 1)


def test_roles_groups_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "roles.groups.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.roles.groups.delete(
            id="id",
            groups=["groups", "groups"],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/roles/id/groups", None, 1)


def test_roles_groups_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "roles.groups.delete.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.roles.groups.delete(
            id="id",
            groups=["groups", "groups"],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/roles/id/groups", None, 1)
