import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ForbiddenError,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
    UpdateEnabledClientConnectionsRequestContentItem,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_connections_clients_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "connections.clients.get.0"
    client = get_client(test_id)
    client.connections.clients.get(
        id="id",
        take=1,
        from_="from",
    )
    verify_request_count(test_id, "GET", "/connections/id/clients", {"take": "1", "from": "from"}, 1)


def test_connections_clients_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.clients.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.clients.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/clients", None, 1)


def test_connections_clients_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.clients.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.clients.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/clients", None, 1)


def test_connections_clients_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.clients.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.clients.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/clients", None, 1)


def test_connections_clients_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.clients.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.clients.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/clients", None, 1)


def test_connections_clients_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "connections.clients.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.connections.clients.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/clients", None, 1)


def test_connections_clients_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "connections.clients.update.0"
    client = get_client(test_id)
    client.connections.clients.update(
        id="id",
        request=[
            UpdateEnabledClientConnectionsRequestContentItem(
                client_id="client_id",
                status=True,
            )
        ],
    )
    verify_request_count(test_id, "PATCH", "/connections/id/clients", None, 1)


def test_connections_clients_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.clients.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.clients.update(
            id="id",
            request=[
                UpdateEnabledClientConnectionsRequestContentItem(
                    client_id="client_id",
                    status=True,
                ),
                UpdateEnabledClientConnectionsRequestContentItem(
                    client_id="client_id",
                    status=True,
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/connections/id/clients", None, 1)


def test_connections_clients_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.clients.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.clients.update(
            id="id",
            request=[
                UpdateEnabledClientConnectionsRequestContentItem(
                    client_id="client_id",
                    status=True,
                ),
                UpdateEnabledClientConnectionsRequestContentItem(
                    client_id="client_id",
                    status=True,
                ),
            ],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/connections/id/clients", None, 1)


def test_connections_clients_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.clients.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.clients.update(
            id="id",
            request=[
                UpdateEnabledClientConnectionsRequestContentItem(
                    client_id="client_id",
                    status=True,
                ),
                UpdateEnabledClientConnectionsRequestContentItem(
                    client_id="client_id",
                    status=True,
                ),
            ],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/connections/id/clients", None, 1)


def test_connections_clients_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.clients.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.clients.update(
            id="id",
            request=[
                UpdateEnabledClientConnectionsRequestContentItem(
                    client_id="client_id",
                    status=True,
                ),
                UpdateEnabledClientConnectionsRequestContentItem(
                    client_id="client_id",
                    status=True,
                ),
            ],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/connections/id/clients", None, 1)


def test_connections_clients_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "connections.clients.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.connections.clients.update(
            id="id",
            request=[
                UpdateEnabledClientConnectionsRequestContentItem(
                    client_id="client_id",
                    status=True,
                ),
                UpdateEnabledClientConnectionsRequestContentItem(
                    client_id="client_id",
                    status=True,
                ),
            ],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/connections/id/clients", None, 1)
