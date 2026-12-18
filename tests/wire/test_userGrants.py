import pytest
from .conftest import get_client, verify_request_count

from auth0.management import ForbiddenError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_userGrants_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "user_grants.list_.0"
    client = get_client(test_id)
    client.user_grants.list(
        per_page=1,
        page=1,
        include_totals=True,
        user_id="user_id",
        client_id="client_id",
        audience="audience",
    )
    verify_request_count(
        test_id,
        "GET",
        "/grants",
        {
            "per_page": "1",
            "page": "1",
            "include_totals": "true",
            "user_id": "user_id",
            "client_id": "client_id",
            "audience": "audience",
        },
        1,
    )


def test_userGrants_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user_grants.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.user_grants.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/grants", None, 1)


def test_userGrants_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "user_grants.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.user_grants.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/grants", None, 1)


def test_userGrants_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user_grants.list_.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.user_grants.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/grants", None, 1)


def test_userGrants_delete_by_user_id() -> None:
    """Test deleteByUserId endpoint with WireMock"""
    test_id = "user_grants.delete_by_user_id.0"
    client = get_client(test_id)
    client.user_grants.delete_by_user_id(
        user_id="user_id",
    )
    verify_request_count(test_id, "DELETE", "/grants", {"user_id": "user_id"}, 1)


def test_userGrants_delete_by_user_id_throws_unauthorized_error() -> None:
    """Test deleteByUserId endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user_grants.delete_by_user_id.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.user_grants.delete_by_user_id(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/grants", {"user_id": "user_id"}, 1)


def test_userGrants_delete_by_user_id_throws_forbidden_error() -> None:
    """Test deleteByUserId endpoint error response (ForbiddenError) with WireMock"""
    test_id = "user_grants.delete_by_user_id.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.user_grants.delete_by_user_id(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/grants", {"user_id": "user_id"}, 1)


def test_userGrants_delete_by_user_id_throws_too_many_requests_error() -> None:
    """Test deleteByUserId endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user_grants.delete_by_user_id.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.user_grants.delete_by_user_id(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/grants", {"user_id": "user_id"}, 1)


def test_userGrants_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "user_grants.delete.0"
    client = get_client(test_id)
    client.user_grants.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/grants/id", None, 1)


def test_userGrants_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user_grants.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.user_grants.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/grants/id", None, 1)


def test_userGrants_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "user_grants.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.user_grants.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/grants/id", None, 1)


def test_userGrants_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user_grants.delete.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.user_grants.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/grants/id", None, 1)
