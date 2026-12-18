import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_groups_members_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "groups.members.get.0"
    client = get_client(test_id)
    client.groups.members.get(
        id="id",
        fields="fields",
        include_fields=True,
        from_="from",
        take=1,
    )
    verify_request_count(
        test_id,
        "GET",
        "/groups/id/members",
        {"fields": "fields", "include_fields": "true", "from": "from", "take": "1"},
        1,
    )


def test_groups_members_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "groups.members.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.groups.members.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/groups/id/members", None, 1)


def test_groups_members_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "groups.members.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.groups.members.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/groups/id/members", None, 1)


def test_groups_members_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "groups.members.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.groups.members.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/groups/id/members", None, 1)


def test_groups_members_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "groups.members.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.groups.members.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/groups/id/members", None, 1)


def test_groups_members_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "groups.members.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.groups.members.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/groups/id/members", None, 1)
