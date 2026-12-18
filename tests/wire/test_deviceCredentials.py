import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ConflictError, ForbiddenError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_deviceCredentials_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "device_credentials.list_.0"
    client = get_client(test_id)
    client.device_credentials.list(
        page=1,
        per_page=1,
        include_totals=True,
        fields="fields",
        include_fields=True,
        user_id="user_id",
        client_id="client_id",
        type="public_key",
    )
    verify_request_count(
        test_id,
        "GET",
        "/device-credentials",
        {
            "page": "1",
            "per_page": "1",
            "include_totals": "true",
            "fields": "fields",
            "include_fields": "true",
            "user_id": "user_id",
            "client_id": "client_id",
            "type": "public_key",
        },
        1,
    )


def test_deviceCredentials_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "device_credentials.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.device_credentials.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/device-credentials", None, 1)


def test_deviceCredentials_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "device_credentials.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.device_credentials.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/device-credentials", None, 1)


def test_deviceCredentials_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "device_credentials.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.device_credentials.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/device-credentials", None, 1)


def test_deviceCredentials_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "device_credentials.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.device_credentials.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/device-credentials", None, 1)


def test_deviceCredentials_create_public_key() -> None:
    """Test createPublicKey endpoint with WireMock"""
    test_id = "device_credentials.create_public_key.0"
    client = get_client(test_id)
    client.device_credentials.create_public_key(
        device_name="device_name",
        type="public_key",
        value="value",
        device_id="device_id",
    )
    verify_request_count(test_id, "POST", "/device-credentials", None, 1)


def test_deviceCredentials_create_public_key_throws_bad_request_error() -> None:
    """Test createPublicKey endpoint error response (BadRequestError) with WireMock"""
    test_id = "device_credentials.create_public_key.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.device_credentials.create_public_key(
            device_name="x",
            type="public_key",
            value="x",
            device_id="device_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/device-credentials", None, 1)


def test_deviceCredentials_create_public_key_throws_unauthorized_error() -> None:
    """Test createPublicKey endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "device_credentials.create_public_key.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.device_credentials.create_public_key(
            device_name="x",
            type="public_key",
            value="x",
            device_id="device_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/device-credentials", None, 1)


def test_deviceCredentials_create_public_key_throws_forbidden_error() -> None:
    """Test createPublicKey endpoint error response (ForbiddenError) with WireMock"""
    test_id = "device_credentials.create_public_key.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.device_credentials.create_public_key(
            device_name="x",
            type="public_key",
            value="x",
            device_id="device_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/device-credentials", None, 1)


def test_deviceCredentials_create_public_key_throws_conflict_error() -> None:
    """Test createPublicKey endpoint error response (ConflictError) with WireMock"""
    test_id = "device_credentials.create_public_key.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.device_credentials.create_public_key(
            device_name="x",
            type="public_key",
            value="x",
            device_id="device_id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/device-credentials", None, 1)


def test_deviceCredentials_create_public_key_throws_too_many_requests_error() -> None:
    """Test createPublicKey endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "device_credentials.create_public_key.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.device_credentials.create_public_key(
            device_name="x",
            type="public_key",
            value="x",
            device_id="device_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/device-credentials", None, 1)


def test_deviceCredentials_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "device_credentials.delete.0"
    client = get_client(test_id)
    client.device_credentials.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/device-credentials/id", None, 1)


def test_deviceCredentials_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "device_credentials.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.device_credentials.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/device-credentials/id", None, 1)


def test_deviceCredentials_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "device_credentials.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.device_credentials.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/device-credentials/id", None, 1)


def test_deviceCredentials_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "device_credentials.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.device_credentials.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/device-credentials/id", None, 1)


def test_deviceCredentials_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "device_credentials.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.device_credentials.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/device-credentials/id", None, 1)
