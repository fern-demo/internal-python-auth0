import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    InternalServerError,
    NetworkAclAction,
    NetworkAclRule,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_networkAcls_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "network_acls.list_.0"
    client = get_client(test_id)
    client.network_acls.list(
        page=1,
        per_page=1,
        include_totals=True,
    )
    verify_request_count(test_id, "GET", "/network-acls", {"page": "1", "per_page": "1", "include_totals": "true"}, 1)


def test_networkAcls_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "network_acls.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.network_acls.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/network-acls", None, 1)


def test_networkAcls_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "network_acls.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.network_acls.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/network-acls", None, 1)


def test_networkAcls_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "network_acls.list_.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.network_acls.list()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/network-acls", None, 1)


def test_networkAcls_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "network_acls.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.network_acls.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/network-acls", None, 1)


def test_networkAcls_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "network_acls.create.0"
    client = get_client(test_id)
    client.network_acls.create(
        description="description",
        active=True,
        rule=NetworkAclRule(
            action=NetworkAclAction(),
            scope="management",
        ),
    )
    verify_request_count(test_id, "POST", "/network-acls", None, 1)


def test_networkAcls_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "network_acls.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.network_acls.create(
            description="description",
            active=True,
            rule=NetworkAclRule(
                action=NetworkAclAction(),
                scope="management",
            ),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/network-acls", None, 1)


def test_networkAcls_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "network_acls.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.network_acls.create(
            description="description",
            active=True,
            rule=NetworkAclRule(
                action=NetworkAclAction(),
                scope="management",
            ),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/network-acls", None, 1)


def test_networkAcls_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "network_acls.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.network_acls.create(
            description="description",
            active=True,
            rule=NetworkAclRule(
                action=NetworkAclAction(),
                scope="management",
            ),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/network-acls", None, 1)


def test_networkAcls_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "network_acls.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.network_acls.create(
            description="description",
            active=True,
            rule=NetworkAclRule(
                action=NetworkAclAction(),
                scope="management",
            ),
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/network-acls", None, 1)


def test_networkAcls_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "network_acls.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.network_acls.create(
            description="description",
            active=True,
            rule=NetworkAclRule(
                action=NetworkAclAction(),
                scope="management",
            ),
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/network-acls", None, 1)


def test_networkAcls_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "network_acls.create.6"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.network_acls.create(
            description="description",
            active=True,
            rule=NetworkAclRule(
                action=NetworkAclAction(),
                scope="management",
            ),
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/network-acls", None, 1)


def test_networkAcls_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "network_acls.get.0"
    client = get_client(test_id)
    client.network_acls.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/network-acls/id", None, 1)


def test_networkAcls_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "network_acls.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.network_acls.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/network-acls/id", None, 1)


def test_networkAcls_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "network_acls.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.network_acls.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/network-acls/id", None, 1)


def test_networkAcls_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "network_acls.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.network_acls.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/network-acls/id", None, 1)


def test_networkAcls_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "network_acls.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.network_acls.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/network-acls/id", None, 1)


def test_networkAcls_set_() -> None:
    """Test set endpoint with WireMock"""
    test_id = "network_acls.set_.0"
    client = get_client(test_id)
    client.network_acls.set(
        id="id",
        description="description",
        active=True,
        rule=NetworkAclRule(
            action=NetworkAclAction(),
            scope="management",
        ),
    )
    verify_request_count(test_id, "PUT", "/network-acls/id", None, 1)


def test_networkAcls_set__throws_bad_request_error() -> None:
    """Test set endpoint error response (BadRequestError) with WireMock"""
    test_id = "network_acls.set_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.network_acls.set(
            id="id",
            description="description",
            active=True,
            rule=NetworkAclRule(
                action=NetworkAclAction(),
                scope="management",
            ),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/network-acls/id", None, 1)


def test_networkAcls_set__throws_unauthorized_error() -> None:
    """Test set endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "network_acls.set_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.network_acls.set(
            id="id",
            description="description",
            active=True,
            rule=NetworkAclRule(
                action=NetworkAclAction(),
                scope="management",
            ),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/network-acls/id", None, 1)


def test_networkAcls_set__throws_forbidden_error() -> None:
    """Test set endpoint error response (ForbiddenError) with WireMock"""
    test_id = "network_acls.set_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.network_acls.set(
            id="id",
            description="description",
            active=True,
            rule=NetworkAclRule(
                action=NetworkAclAction(),
                scope="management",
            ),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/network-acls/id", None, 1)


def test_networkAcls_set__throws_not_found_error() -> None:
    """Test set endpoint error response (NotFoundError) with WireMock"""
    test_id = "network_acls.set_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.network_acls.set(
            id="id",
            description="description",
            active=True,
            rule=NetworkAclRule(
                action=NetworkAclAction(),
                scope="management",
            ),
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/network-acls/id", None, 1)


def test_networkAcls_set__throws_too_many_requests_error() -> None:
    """Test set endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "network_acls.set_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.network_acls.set(
            id="id",
            description="description",
            active=True,
            rule=NetworkAclRule(
                action=NetworkAclAction(),
                scope="management",
            ),
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/network-acls/id", None, 1)


def test_networkAcls_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "network_acls.delete.0"
    client = get_client(test_id)
    client.network_acls.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/network-acls/id", None, 1)


def test_networkAcls_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "network_acls.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.network_acls.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/network-acls/id", None, 1)


def test_networkAcls_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "network_acls.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.network_acls.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/network-acls/id", None, 1)


def test_networkAcls_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "network_acls.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.network_acls.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/network-acls/id", None, 1)


def test_networkAcls_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "network_acls.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.network_acls.delete(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/network-acls/id", None, 1)


def test_networkAcls_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "network_acls.delete.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.network_acls.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/network-acls/id", None, 1)


def test_networkAcls_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "network_acls.update.0"
    client = get_client(test_id)
    client.network_acls.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/network-acls/id", None, 1)


def test_networkAcls_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "network_acls.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.network_acls.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/network-acls/id", None, 1)


def test_networkAcls_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "network_acls.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.network_acls.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/network-acls/id", None, 1)


def test_networkAcls_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "network_acls.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.network_acls.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/network-acls/id", None, 1)


def test_networkAcls_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "network_acls.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.network_acls.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/network-acls/id", None, 1)


def test_networkAcls_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "network_acls.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.network_acls.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/network-acls/id", None, 1)
