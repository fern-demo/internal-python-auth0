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


def test_keys_networkAcls_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "keys.network_acls.list_.0"
    client = get_client(test_id)
    client.keys.network_acls.list()
    verify_request_count(test_id, "GET", "/keys/network-acls", None, 1)


def test_keys_networkAcls_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "keys.network_acls.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.keys.network_acls.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/network-acls", None, 1)


def test_keys_networkAcls_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "keys.network_acls.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.keys.network_acls.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/network-acls", None, 1)


def test_keys_networkAcls_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "keys.network_acls.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.keys.network_acls.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/network-acls", None, 1)


def test_keys_networkAcls_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "keys.network_acls.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.keys.network_acls.list()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/network-acls", None, 1)


def test_keys_networkAcls_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "keys.network_acls.list_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.keys.network_acls.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/network-acls", None, 1)


def test_keys_networkAcls_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "keys.network_acls.create.0"
    client = get_client(test_id)
    client.keys.network_acls.create(
        name="name",
        alg="hmac-sha256",
        value="value",
    )
    verify_request_count(test_id, "POST", "/keys/network-acls", None, 1)


def test_keys_networkAcls_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "keys.network_acls.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.keys.network_acls.create(
            name="name",
            alg="hmac-sha256",
            value="value",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/network-acls", None, 1)


def test_keys_networkAcls_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "keys.network_acls.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.keys.network_acls.create(
            name="name",
            alg="hmac-sha256",
            value="value",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/network-acls", None, 1)


def test_keys_networkAcls_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "keys.network_acls.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.keys.network_acls.create(
            name="name",
            alg="hmac-sha256",
            value="value",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/network-acls", None, 1)


def test_keys_networkAcls_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "keys.network_acls.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.keys.network_acls.create(
            name="name",
            alg="hmac-sha256",
            value="value",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/network-acls", None, 1)


def test_keys_networkAcls_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "keys.network_acls.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.keys.network_acls.create(
            name="name",
            alg="hmac-sha256",
            value="value",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/network-acls", None, 1)


def test_keys_networkAcls_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "keys.network_acls.get.0"
    client = get_client(test_id)
    client.keys.network_acls.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/keys/network-acls/id", None, 1)


def test_keys_networkAcls_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "keys.network_acls.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.keys.network_acls.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/network-acls/id", None, 1)


def test_keys_networkAcls_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "keys.network_acls.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.keys.network_acls.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/network-acls/id", None, 1)


def test_keys_networkAcls_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "keys.network_acls.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.keys.network_acls.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/network-acls/id", None, 1)


def test_keys_networkAcls_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "keys.network_acls.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.keys.network_acls.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/network-acls/id", None, 1)


def test_keys_networkAcls_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "keys.network_acls.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.keys.network_acls.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/network-acls/id", None, 1)


def test_keys_networkAcls_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "keys.network_acls.delete.0"
    client = get_client(test_id)
    client.keys.network_acls.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/keys/network-acls/id", None, 1)


def test_keys_networkAcls_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "keys.network_acls.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.keys.network_acls.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/keys/network-acls/id", None, 1)


def test_keys_networkAcls_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "keys.network_acls.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.keys.network_acls.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/keys/network-acls/id", None, 1)


def test_keys_networkAcls_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "keys.network_acls.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.keys.network_acls.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/keys/network-acls/id", None, 1)


def test_keys_networkAcls_delete_throws_conflict_error() -> None:
    """Test delete endpoint error response (ConflictError) with WireMock"""
    test_id = "keys.network_acls.delete.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.keys.network_acls.delete(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/keys/network-acls/id", None, 1)


def test_keys_networkAcls_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "keys.network_acls.delete.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.keys.network_acls.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/keys/network-acls/id", None, 1)
