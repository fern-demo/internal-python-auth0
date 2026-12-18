import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_userBlocks_list_by_identifier() -> None:
    """Test listByIdentifier endpoint with WireMock"""
    test_id = "user_blocks.list_by_identifier.0"
    client = get_client(test_id)
    client.user_blocks.list_by_identifier(
        identifier="identifier",
        consider_brute_force_enablement=True,
    )
    verify_request_count(
        test_id, "GET", "/user-blocks", {"identifier": "identifier", "consider_brute_force_enablement": "true"}, 1
    )


def test_userBlocks_list_by_identifier_throws_bad_request_error() -> None:
    """Test listByIdentifier endpoint error response (BadRequestError) with WireMock"""
    test_id = "user_blocks.list_by_identifier.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.user_blocks.list_by_identifier(
            identifier="identifier",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-blocks", {"identifier": "identifier"}, 1)


def test_userBlocks_list_by_identifier_throws_unauthorized_error() -> None:
    """Test listByIdentifier endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user_blocks.list_by_identifier.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.user_blocks.list_by_identifier(
            identifier="identifier",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-blocks", {"identifier": "identifier"}, 1)


def test_userBlocks_list_by_identifier_throws_forbidden_error() -> None:
    """Test listByIdentifier endpoint error response (ForbiddenError) with WireMock"""
    test_id = "user_blocks.list_by_identifier.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.user_blocks.list_by_identifier(
            identifier="identifier",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-blocks", {"identifier": "identifier"}, 1)


def test_userBlocks_list_by_identifier_throws_too_many_requests_error() -> None:
    """Test listByIdentifier endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user_blocks.list_by_identifier.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.user_blocks.list_by_identifier(
            identifier="identifier",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-blocks", {"identifier": "identifier"}, 1)


def test_userBlocks_delete_by_identifier() -> None:
    """Test deleteByIdentifier endpoint with WireMock"""
    test_id = "user_blocks.delete_by_identifier.0"
    client = get_client(test_id)
    client.user_blocks.delete_by_identifier(
        identifier="identifier",
    )
    verify_request_count(test_id, "DELETE", "/user-blocks", {"identifier": "identifier"}, 1)


def test_userBlocks_delete_by_identifier_throws_bad_request_error() -> None:
    """Test deleteByIdentifier endpoint error response (BadRequestError) with WireMock"""
    test_id = "user_blocks.delete_by_identifier.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.user_blocks.delete_by_identifier(
            identifier="identifier",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/user-blocks", {"identifier": "identifier"}, 1)


def test_userBlocks_delete_by_identifier_throws_unauthorized_error() -> None:
    """Test deleteByIdentifier endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user_blocks.delete_by_identifier.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.user_blocks.delete_by_identifier(
            identifier="identifier",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/user-blocks", {"identifier": "identifier"}, 1)


def test_userBlocks_delete_by_identifier_throws_forbidden_error() -> None:
    """Test deleteByIdentifier endpoint error response (ForbiddenError) with WireMock"""
    test_id = "user_blocks.delete_by_identifier.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.user_blocks.delete_by_identifier(
            identifier="identifier",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/user-blocks", {"identifier": "identifier"}, 1)


def test_userBlocks_delete_by_identifier_throws_too_many_requests_error() -> None:
    """Test deleteByIdentifier endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user_blocks.delete_by_identifier.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.user_blocks.delete_by_identifier(
            identifier="identifier",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/user-blocks", {"identifier": "identifier"}, 1)


def test_userBlocks_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "user_blocks.list_.0"
    client = get_client(test_id)
    client.user_blocks.list(
        id="id",
        consider_brute_force_enablement=True,
    )
    verify_request_count(test_id, "GET", "/user-blocks/id", {"consider_brute_force_enablement": "true"}, 1)


def test_userBlocks_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "user_blocks.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.user_blocks.list(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-blocks/id", None, 1)


def test_userBlocks_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user_blocks.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.user_blocks.list(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-blocks/id", None, 1)


def test_userBlocks_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "user_blocks.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.user_blocks.list(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-blocks/id", None, 1)


def test_userBlocks_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "user_blocks.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.user_blocks.list(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-blocks/id", None, 1)


def test_userBlocks_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user_blocks.list_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.user_blocks.list(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-blocks/id", None, 1)


def test_userBlocks_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "user_blocks.delete.0"
    client = get_client(test_id)
    client.user_blocks.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/user-blocks/id", None, 1)


def test_userBlocks_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "user_blocks.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.user_blocks.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/user-blocks/id", None, 1)


def test_userBlocks_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user_blocks.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.user_blocks.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/user-blocks/id", None, 1)


def test_userBlocks_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "user_blocks.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.user_blocks.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/user-blocks/id", None, 1)


def test_userBlocks_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "user_blocks.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.user_blocks.delete(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/user-blocks/id", None, 1)


def test_userBlocks_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user_blocks.delete.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.user_blocks.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/user-blocks/id", None, 1)
