import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_clients_credentials_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "clients.credentials.list_.0"
    client = get_client(test_id)
    client.clients.credentials.list(
        client_id="client_id",
    )
    verify_request_count(test_id, "GET", "/clients/client_id/credentials", None, 1)


def test_clients_credentials_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "clients.credentials.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.clients.credentials.list(
            client_id="client_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/client_id/credentials", None, 1)


def test_clients_credentials_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "clients.credentials.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.clients.credentials.list(
            client_id="client_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/client_id/credentials", None, 1)


def test_clients_credentials_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "clients.credentials.list_.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.clients.credentials.list(
            client_id="client_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/client_id/credentials", None, 1)


def test_clients_credentials_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "clients.credentials.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.clients.credentials.list(
            client_id="client_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/client_id/credentials", None, 1)


def test_clients_credentials_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "clients.credentials.create.0"
    client = get_client(test_id)
    client.clients.credentials.create(
        client_id="client_id",
        credential_type="public_key",
    )
    verify_request_count(test_id, "POST", "/clients/client_id/credentials", None, 1)


def test_clients_credentials_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "clients.credentials.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.clients.credentials.create(
            client_id="client_id",
            credential_type="public_key",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/client_id/credentials", None, 1)


def test_clients_credentials_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "clients.credentials.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.clients.credentials.create(
            client_id="client_id",
            credential_type="public_key",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/client_id/credentials", None, 1)


def test_clients_credentials_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "clients.credentials.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.clients.credentials.create(
            client_id="client_id",
            credential_type="public_key",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/client_id/credentials", None, 1)


def test_clients_credentials_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "clients.credentials.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.clients.credentials.create(
            client_id="client_id",
            credential_type="public_key",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/client_id/credentials", None, 1)


def test_clients_credentials_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "clients.credentials.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.clients.credentials.create(
            client_id="client_id",
            credential_type="public_key",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/clients/client_id/credentials", None, 1)


def test_clients_credentials_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "clients.credentials.get.0"
    client = get_client(test_id)
    client.clients.credentials.get(
        client_id="client_id",
        credential_id="credential_id",
    )
    verify_request_count(test_id, "GET", "/clients/client_id/credentials/credential_id", None, 1)


def test_clients_credentials_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "clients.credentials.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.clients.credentials.get(
            client_id="client_id",
            credential_id="credential_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/client_id/credentials/credential_id", None, 1)


def test_clients_credentials_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "clients.credentials.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.clients.credentials.get(
            client_id="client_id",
            credential_id="credential_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/client_id/credentials/credential_id", None, 1)


def test_clients_credentials_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "clients.credentials.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.clients.credentials.get(
            client_id="client_id",
            credential_id="credential_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/client_id/credentials/credential_id", None, 1)


def test_clients_credentials_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "clients.credentials.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.clients.credentials.get(
            client_id="client_id",
            credential_id="credential_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/clients/client_id/credentials/credential_id", None, 1)


def test_clients_credentials_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "clients.credentials.delete.0"
    client = get_client(test_id)
    client.clients.credentials.delete(
        client_id="client_id",
        credential_id="credential_id",
    )
    verify_request_count(test_id, "DELETE", "/clients/client_id/credentials/credential_id", None, 1)


def test_clients_credentials_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "clients.credentials.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.clients.credentials.delete(
            client_id="client_id",
            credential_id="credential_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/clients/client_id/credentials/credential_id", None, 1)


def test_clients_credentials_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "clients.credentials.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.clients.credentials.delete(
            client_id="client_id",
            credential_id="credential_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/clients/client_id/credentials/credential_id", None, 1)


def test_clients_credentials_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "clients.credentials.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.clients.credentials.delete(
            client_id="client_id",
            credential_id="credential_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/clients/client_id/credentials/credential_id", None, 1)


def test_clients_credentials_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "clients.credentials.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.clients.credentials.delete(
            client_id="client_id",
            credential_id="credential_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/clients/client_id/credentials/credential_id", None, 1)


def test_clients_credentials_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "clients.credentials.update.0"
    client = get_client(test_id)
    client.clients.credentials.update(
        client_id="client_id",
        credential_id="credential_id",
    )
    verify_request_count(test_id, "PATCH", "/clients/client_id/credentials/credential_id", None, 1)


def test_clients_credentials_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "clients.credentials.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.clients.credentials.update(
            client_id="client_id",
            credential_id="credential_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/clients/client_id/credentials/credential_id", None, 1)


def test_clients_credentials_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "clients.credentials.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.clients.credentials.update(
            client_id="client_id",
            credential_id="credential_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/clients/client_id/credentials/credential_id", None, 1)


def test_clients_credentials_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "clients.credentials.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.clients.credentials.update(
            client_id="client_id",
            credential_id="credential_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/clients/client_id/credentials/credential_id", None, 1)


def test_clients_credentials_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "clients.credentials.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.clients.credentials.update(
            client_id="client_id",
            credential_id="credential_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/clients/client_id/credentials/credential_id", None, 1)


def test_clients_credentials_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "clients.credentials.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.clients.credentials.update(
            client_id="client_id",
            credential_id="credential_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/clients/client_id/credentials/credential_id", None, 1)
