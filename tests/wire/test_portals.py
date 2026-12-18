import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    InternalServerError,
    NotFoundError,
    PortalClientSecretPostRequest,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_portals_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "portals.list_.0"
    client = get_client(test_id)
    client.portals.list()
    verify_request_count(test_id, "GET", "/portals", None, 1)


def test_portals_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "portals.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.portals.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/portals", None, 1)


def test_portals_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "portals.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.portals.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/portals", None, 1)


def test_portals_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "portals.list_.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.portals.list()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/portals", None, 1)


def test_portals_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "portals.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.portals.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/portals", None, 1)


def test_portals_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "portals.list_.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.portals.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/portals", None, 1)


def test_portals_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "portals.create.0"
    client = get_client(test_id)
    client.portals.create(
        slug="slug",
        name="name",
        client=PortalClientSecretPostRequest(
            token_endpoint_auth_method="client_secret_post",
            client_id="client_id",
            client_secret="client_secret",
        ),
    )
    verify_request_count(test_id, "POST", "/portals", None, 1)


def test_portals_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "portals.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.portals.create(
            slug="slug",
            name="x",
            client=PortalClientSecretPostRequest(
                token_endpoint_auth_method="client_secret_post",
                client_id="client_id",
                client_secret="x",
            ),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/portals", None, 1)


def test_portals_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "portals.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.portals.create(
            slug="slug",
            name="x",
            client=PortalClientSecretPostRequest(
                token_endpoint_auth_method="client_secret_post",
                client_id="client_id",
                client_secret="x",
            ),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/portals", None, 1)


def test_portals_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "portals.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.portals.create(
            slug="slug",
            name="x",
            client=PortalClientSecretPostRequest(
                token_endpoint_auth_method="client_secret_post",
                client_id="client_id",
                client_secret="x",
            ),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/portals", None, 1)


def test_portals_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "portals.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.portals.create(
            slug="slug",
            name="x",
            client=PortalClientSecretPostRequest(
                token_endpoint_auth_method="client_secret_post",
                client_id="client_id",
                client_secret="x",
            ),
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/portals", None, 1)


def test_portals_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "portals.create.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.portals.create(
            slug="slug",
            name="x",
            client=PortalClientSecretPostRequest(
                token_endpoint_auth_method="client_secret_post",
                client_id="client_id",
                client_secret="x",
            ),
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/portals", None, 1)


def test_portals_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "portals.create.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.portals.create(
            slug="slug",
            name="x",
            client=PortalClientSecretPostRequest(
                token_endpoint_auth_method="client_secret_post",
                client_id="client_id",
                client_secret="x",
            ),
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/portals", None, 1)


def test_portals_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "portals.create.7"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.portals.create(
            slug="slug",
            name="x",
            client=PortalClientSecretPostRequest(
                token_endpoint_auth_method="client_secret_post",
                client_id="client_id",
                client_secret="x",
            ),
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/portals", None, 1)


def test_portals_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "portals.get.0"
    client = get_client(test_id)
    client.portals.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/portals/id", None, 1)


def test_portals_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "portals.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.portals.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/portals/id", None, 1)


def test_portals_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "portals.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.portals.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/portals/id", None, 1)


def test_portals_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "portals.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.portals.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/portals/id", None, 1)


def test_portals_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "portals.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.portals.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/portals/id", None, 1)


def test_portals_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "portals.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.portals.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/portals/id", None, 1)


def test_portals_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "portals.get.6"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.portals.get(
            id="id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/portals/id", None, 1)


def test_portals_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "portals.delete.0"
    client = get_client(test_id)
    client.portals.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/portals/id", None, 1)


def test_portals_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "portals.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.portals.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/portals/id", None, 1)


def test_portals_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "portals.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.portals.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/portals/id", None, 1)


def test_portals_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "portals.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.portals.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/portals/id", None, 1)


def test_portals_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "portals.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.portals.delete(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/portals/id", None, 1)


def test_portals_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "portals.delete.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.portals.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/portals/id", None, 1)


def test_portals_delete_throws_internal_server_error() -> None:
    """Test delete endpoint error response (InternalServerError) with WireMock"""
    test_id = "portals.delete.6"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.portals.delete(
            id="id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/portals/id", None, 1)


def test_portals_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "portals.update.0"
    client = get_client(test_id)
    client.portals.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/portals/id", None, 1)


def test_portals_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "portals.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.portals.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/portals/id", None, 1)


def test_portals_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "portals.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.portals.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/portals/id", None, 1)


def test_portals_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "portals.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.portals.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/portals/id", None, 1)


def test_portals_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "portals.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.portals.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/portals/id", None, 1)


def test_portals_update_throws_conflict_error() -> None:
    """Test update endpoint error response (ConflictError) with WireMock"""
    test_id = "portals.update.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.portals.update(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/portals/id", None, 1)


def test_portals_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "portals.update.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.portals.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/portals/id", None, 1)


def test_portals_update_throws_internal_server_error() -> None:
    """Test update endpoint error response (InternalServerError) with WireMock"""
    test_id = "portals.update.7"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.portals.update(
            id="id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/portals/id", None, 1)
