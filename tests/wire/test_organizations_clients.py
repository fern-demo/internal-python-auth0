import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    CreateOrganizationClientRequestItem,
    ForbiddenError,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_organizations_clients_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "organizations.clients.list_.0"
    client = get_client(test_id)
    client.organizations.clients.list(
        id="id",
        from_="from",
        take=1,
    )
    verify_request_count(test_id, "GET", "/organizations/id/clients", {"from": "from", "take": "1"}, 1)


def test_organizations_clients_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.clients.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.clients.list(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/clients", None, 1)


def test_organizations_clients_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.clients.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.clients.list(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/clients", None, 1)


def test_organizations_clients_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.clients.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.clients.list(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/clients", None, 1)


def test_organizations_clients_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.clients.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.clients.list(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/clients", None, 1)


def test_organizations_clients_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.clients.list_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.clients.list(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/clients", None, 1)


def test_organizations_clients_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "organizations.clients.create.0"
    client = get_client(test_id)
    client.organizations.clients.create(
        id="id",
        clients=[
            CreateOrganizationClientRequestItem(
                client_id="client_id",
                use_for_member_access=True,
            )
        ],
    )
    verify_request_count(test_id, "POST", "/organizations/id/clients", None, 1)


def test_organizations_clients_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.clients.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.clients.create(
            id="id",
            clients=[
                CreateOrganizationClientRequestItem(
                    client_id="client_id",
                    use_for_member_access=True,
                ),
                CreateOrganizationClientRequestItem(
                    client_id="client_id",
                    use_for_member_access=True,
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/clients", None, 1)


def test_organizations_clients_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.clients.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.clients.create(
            id="id",
            clients=[
                CreateOrganizationClientRequestItem(
                    client_id="client_id",
                    use_for_member_access=True,
                ),
                CreateOrganizationClientRequestItem(
                    client_id="client_id",
                    use_for_member_access=True,
                ),
            ],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/clients", None, 1)


def test_organizations_clients_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.clients.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.clients.create(
            id="id",
            clients=[
                CreateOrganizationClientRequestItem(
                    client_id="client_id",
                    use_for_member_access=True,
                ),
                CreateOrganizationClientRequestItem(
                    client_id="client_id",
                    use_for_member_access=True,
                ),
            ],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/clients", None, 1)


def test_organizations_clients_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.clients.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.clients.create(
            id="id",
            clients=[
                CreateOrganizationClientRequestItem(
                    client_id="client_id",
                    use_for_member_access=True,
                ),
                CreateOrganizationClientRequestItem(
                    client_id="client_id",
                    use_for_member_access=True,
                ),
            ],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/clients", None, 1)


def test_organizations_clients_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "organizations.clients.create.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.organizations.clients.create(
            id="id",
            clients=[
                CreateOrganizationClientRequestItem(
                    client_id="client_id",
                    use_for_member_access=True,
                ),
                CreateOrganizationClientRequestItem(
                    client_id="client_id",
                    use_for_member_access=True,
                ),
            ],
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/clients", None, 1)


def test_organizations_clients_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.clients.create.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.clients.create(
            id="id",
            clients=[
                CreateOrganizationClientRequestItem(
                    client_id="client_id",
                    use_for_member_access=True,
                ),
                CreateOrganizationClientRequestItem(
                    client_id="client_id",
                    use_for_member_access=True,
                ),
            ],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/clients", None, 1)


def test_organizations_clients_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "organizations.clients.delete.0"
    client = get_client(test_id)
    client.organizations.clients.delete(
        id="id",
        clients=["clients"],
    )
    verify_request_count(test_id, "DELETE", "/organizations/id/clients", None, 1)


def test_organizations_clients_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.clients.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.clients.delete(
            id="id",
            clients=["clients", "clients"],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/clients", None, 1)


def test_organizations_clients_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.clients.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.clients.delete(
            id="id",
            clients=["clients", "clients"],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/clients", None, 1)


def test_organizations_clients_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.clients.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.clients.delete(
            id="id",
            clients=["clients", "clients"],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/clients", None, 1)


def test_organizations_clients_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.clients.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.clients.delete(
            id="id",
            clients=["clients", "clients"],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/clients", None, 1)


def test_organizations_clients_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.clients.delete.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.clients.delete(
            id="id",
            clients=["clients", "clients"],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/clients", None, 1)


def test_organizations_clients_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "organizations.clients.get.0"
    client = get_client(test_id)
    client.organizations.clients.get(
        id="id",
        client_id="client_id",
    )
    verify_request_count(test_id, "GET", "/organizations/id/clients/client_id", None, 1)


def test_organizations_clients_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.clients.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.clients.get(
            id="id",
            client_id="client_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/clients/client_id", None, 1)


def test_organizations_clients_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.clients.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.clients.get(
            id="id",
            client_id="client_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/clients/client_id", None, 1)


def test_organizations_clients_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.clients.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.clients.get(
            id="id",
            client_id="client_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/clients/client_id", None, 1)


def test_organizations_clients_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.clients.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.clients.get(
            id="id",
            client_id="client_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/clients/client_id", None, 1)


def test_organizations_clients_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.clients.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.clients.get(
            id="id",
            client_id="client_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/clients/client_id", None, 1)


def test_organizations_clients_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "organizations.clients.update.0"
    client = get_client(test_id)
    client.organizations.clients.update(
        id="id",
        client_id="client_id",
    )
    verify_request_count(test_id, "PATCH", "/organizations/id/clients/client_id", None, 1)


def test_organizations_clients_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.clients.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.clients.update(
            id="id",
            client_id="client_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id/clients/client_id", None, 1)


def test_organizations_clients_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.clients.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.clients.update(
            id="id",
            client_id="client_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id/clients/client_id", None, 1)


def test_organizations_clients_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.clients.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.clients.update(
            id="id",
            client_id="client_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id/clients/client_id", None, 1)


def test_organizations_clients_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.clients.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.clients.update(
            id="id",
            client_id="client_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id/clients/client_id", None, 1)


def test_organizations_clients_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.clients.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.clients.update(
            id="id",
            client_id="client_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/organizations/id/clients/client_id", None, 1)
