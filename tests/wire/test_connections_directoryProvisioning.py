import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    CreateDirectoryProvisioningRequestContent,
    ForbiddenError,
    NotFoundError,
    SynchronizedGroupPayload,
    SynchronizedGroupSelectionId,
    TooManyRequestsError,
    UnauthorizedError,
    UpdateDirectoryProvisioningRequestContent,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_connections_directoryProvisioning_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "connections.directory_provisioning.list_.0"
    client = get_client(test_id)
    client.connections.directory_provisioning.list(
        from_="from",
        take=1,
    )
    verify_request_count(test_id, "GET", "/connections-directory-provisionings", {"from": "from", "take": "1"}, 1)


def test_connections_directoryProvisioning_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.directory_provisioning.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.directory_provisioning.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections-directory-provisionings", None, 1)


def test_connections_directoryProvisioning_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.directory_provisioning.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.directory_provisioning.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections-directory-provisionings", None, 1)


def test_connections_directoryProvisioning_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.directory_provisioning.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.directory_provisioning.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections-directory-provisionings", None, 1)


def test_connections_directoryProvisioning_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "connections.directory_provisioning.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.connections.directory_provisioning.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections-directory-provisionings", None, 1)


def test_connections_directoryProvisioning_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "connections.directory_provisioning.get.0"
    client = get_client(test_id)
    client.connections.directory_provisioning.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.directory_provisioning.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.directory_provisioning.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.directory_provisioning.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.directory_provisioning.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.directory_provisioning.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.directory_provisioning.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.directory_provisioning.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.directory_provisioning.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "connections.directory_provisioning.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.connections.directory_provisioning.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "connections.directory_provisioning.create.0"
    client = get_client(test_id)
    client.connections.directory_provisioning.create(
        id="id",
        request=CreateDirectoryProvisioningRequestContent(),
    )
    verify_request_count(test_id, "POST", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.directory_provisioning.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.directory_provisioning.create(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.directory_provisioning.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.directory_provisioning.create(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.directory_provisioning.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.directory_provisioning.create(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.directory_provisioning.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.directory_provisioning.create(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "connections.directory_provisioning.create.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.connections.directory_provisioning.create(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "connections.directory_provisioning.create.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.connections.directory_provisioning.create(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "connections.directory_provisioning.delete.0"
    client = get_client(test_id)
    client.connections.directory_provisioning.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.directory_provisioning.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.directory_provisioning.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.directory_provisioning.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.directory_provisioning.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.directory_provisioning.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.directory_provisioning.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.directory_provisioning.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.directory_provisioning.delete(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "connections.directory_provisioning.delete.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.connections.directory_provisioning.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "connections.directory_provisioning.update.0"
    client = get_client(test_id)
    client.connections.directory_provisioning.update(
        id="id",
        request=UpdateDirectoryProvisioningRequestContent(),
    )
    verify_request_count(test_id, "PATCH", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.directory_provisioning.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.directory_provisioning.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.directory_provisioning.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.directory_provisioning.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.directory_provisioning.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.directory_provisioning.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.directory_provisioning.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.directory_provisioning.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "connections.directory_provisioning.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.connections.directory_provisioning.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/connections/id/directory-provisioning", None, 1)


def test_connections_directoryProvisioning_get_default_mapping() -> None:
    """Test getDefaultMapping endpoint with WireMock"""
    test_id = "connections.directory_provisioning.get_default_mapping.0"
    client = get_client(test_id)
    client.connections.directory_provisioning.get_default_mapping(
        id="id",
    )
    verify_request_count(test_id, "GET", "/connections/id/directory-provisioning/default-mapping", None, 1)


def test_connections_directoryProvisioning_get_default_mapping_throws_bad_request_error() -> None:
    """Test getDefaultMapping endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.directory_provisioning.get_default_mapping.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.directory_provisioning.get_default_mapping(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/directory-provisioning/default-mapping", None, 1)


def test_connections_directoryProvisioning_get_default_mapping_throws_unauthorized_error() -> None:
    """Test getDefaultMapping endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.directory_provisioning.get_default_mapping.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.directory_provisioning.get_default_mapping(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/directory-provisioning/default-mapping", None, 1)


def test_connections_directoryProvisioning_get_default_mapping_throws_forbidden_error() -> None:
    """Test getDefaultMapping endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.directory_provisioning.get_default_mapping.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.directory_provisioning.get_default_mapping(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/directory-provisioning/default-mapping", None, 1)


def test_connections_directoryProvisioning_get_default_mapping_throws_not_found_error() -> None:
    """Test getDefaultMapping endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.directory_provisioning.get_default_mapping.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.directory_provisioning.get_default_mapping(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/directory-provisioning/default-mapping", None, 1)


def test_connections_directoryProvisioning_get_default_mapping_throws_too_many_requests_error() -> None:
    """Test getDefaultMapping endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "connections.directory_provisioning.get_default_mapping.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.connections.directory_provisioning.get_default_mapping(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/directory-provisioning/default-mapping", None, 1)


def test_connections_directoryProvisioning_list_synchronized_groups() -> None:
    """Test listSynchronizedGroups endpoint with WireMock"""
    test_id = "connections.directory_provisioning.list_synchronized_groups.0"
    client = get_client(test_id)
    client.connections.directory_provisioning.list_synchronized_groups(
        id="id",
        from_="from",
        take=1,
        q="q",
    )
    verify_request_count(
        test_id,
        "GET",
        "/connections/id/directory-provisioning/synchronized-groups",
        {"from": "from", "take": "1", "q": "q"},
        1,
    )


def test_connections_directoryProvisioning_list_synchronized_groups_throws_bad_request_error() -> None:
    """Test listSynchronizedGroups endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.directory_provisioning.list_synchronized_groups.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.directory_provisioning.list_synchronized_groups(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_list_synchronized_groups_throws_unauthorized_error() -> None:
    """Test listSynchronizedGroups endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.directory_provisioning.list_synchronized_groups.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.directory_provisioning.list_synchronized_groups(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_list_synchronized_groups_throws_forbidden_error() -> None:
    """Test listSynchronizedGroups endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.directory_provisioning.list_synchronized_groups.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.directory_provisioning.list_synchronized_groups(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_list_synchronized_groups_throws_not_found_error() -> None:
    """Test listSynchronizedGroups endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.directory_provisioning.list_synchronized_groups.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.directory_provisioning.list_synchronized_groups(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_list_synchronized_groups_throws_too_many_requests_error() -> None:
    """Test listSynchronizedGroups endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "connections.directory_provisioning.list_synchronized_groups.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.connections.directory_provisioning.list_synchronized_groups(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_add_synchronized_group_selections() -> None:
    """Test addSynchronizedGroupSelections endpoint with WireMock"""
    test_id = "connections.directory_provisioning.add_synchronized_group_selections.0"
    client = get_client(test_id)
    client.connections.directory_provisioning.add_synchronized_group_selections(
        id="id",
        groups=[
            SynchronizedGroupPayload(
                id="id",
            )
        ],
    )
    verify_request_count(test_id, "POST", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_add_synchronized_group_selections_throws_bad_request_error() -> None:
    """Test addSynchronizedGroupSelections endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.directory_provisioning.add_synchronized_group_selections.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.directory_provisioning.add_synchronized_group_selections(
            id="id",
            groups=[
                SynchronizedGroupPayload(
                    id="x",
                ),
                SynchronizedGroupPayload(
                    id="x",
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_add_synchronized_group_selections_throws_unauthorized_error() -> None:
    """Test addSynchronizedGroupSelections endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.directory_provisioning.add_synchronized_group_selections.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.directory_provisioning.add_synchronized_group_selections(
            id="id",
            groups=[
                SynchronizedGroupPayload(
                    id="x",
                ),
                SynchronizedGroupPayload(
                    id="x",
                ),
            ],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_add_synchronized_group_selections_throws_forbidden_error() -> None:
    """Test addSynchronizedGroupSelections endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.directory_provisioning.add_synchronized_group_selections.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.directory_provisioning.add_synchronized_group_selections(
            id="id",
            groups=[
                SynchronizedGroupPayload(
                    id="x",
                ),
                SynchronizedGroupPayload(
                    id="x",
                ),
            ],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_add_synchronized_group_selections_throws_not_found_error() -> None:
    """Test addSynchronizedGroupSelections endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.directory_provisioning.add_synchronized_group_selections.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.directory_provisioning.add_synchronized_group_selections(
            id="id",
            groups=[
                SynchronizedGroupPayload(
                    id="x",
                ),
                SynchronizedGroupPayload(
                    id="x",
                ),
            ],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_add_synchronized_group_selections_throws_too_many_requests_error() -> None:
    """Test addSynchronizedGroupSelections endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "connections.directory_provisioning.add_synchronized_group_selections.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.connections.directory_provisioning.add_synchronized_group_selections(
            id="id",
            groups=[
                SynchronizedGroupPayload(
                    id="x",
                ),
                SynchronizedGroupPayload(
                    id="x",
                ),
            ],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_set_() -> None:
    """Test set endpoint with WireMock"""
    test_id = "connections.directory_provisioning.set_.0"
    client = get_client(test_id)
    client.connections.directory_provisioning.set(
        id="id",
        groups=[
            SynchronizedGroupPayload(
                id="id",
            )
        ],
    )
    verify_request_count(test_id, "PUT", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_set__throws_bad_request_error() -> None:
    """Test set endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.directory_provisioning.set_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.directory_provisioning.set(
            id="id",
            groups=[
                SynchronizedGroupPayload(
                    id="x",
                ),
                SynchronizedGroupPayload(
                    id="x",
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_set__throws_unauthorized_error() -> None:
    """Test set endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.directory_provisioning.set_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.directory_provisioning.set(
            id="id",
            groups=[
                SynchronizedGroupPayload(
                    id="x",
                ),
                SynchronizedGroupPayload(
                    id="x",
                ),
            ],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_set__throws_forbidden_error() -> None:
    """Test set endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.directory_provisioning.set_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.directory_provisioning.set(
            id="id",
            groups=[
                SynchronizedGroupPayload(
                    id="x",
                ),
                SynchronizedGroupPayload(
                    id="x",
                ),
            ],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_set__throws_not_found_error() -> None:
    """Test set endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.directory_provisioning.set_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.directory_provisioning.set(
            id="id",
            groups=[
                SynchronizedGroupPayload(
                    id="x",
                ),
                SynchronizedGroupPayload(
                    id="x",
                ),
            ],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_set__throws_conflict_error() -> None:
    """Test set endpoint error response (ConflictError) with WireMock"""
    test_id = "connections.directory_provisioning.set_.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.connections.directory_provisioning.set(
            id="id",
            groups=[
                SynchronizedGroupPayload(
                    id="x",
                ),
                SynchronizedGroupPayload(
                    id="x",
                ),
            ],
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_set__throws_too_many_requests_error() -> None:
    """Test set endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "connections.directory_provisioning.set_.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.connections.directory_provisioning.set(
            id="id",
            groups=[
                SynchronizedGroupPayload(
                    id="x",
                ),
                SynchronizedGroupPayload(
                    id="x",
                ),
            ],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_delete_synchronized_group_selections() -> None:
    """Test deleteSynchronizedGroupSelections endpoint with WireMock"""
    test_id = "connections.directory_provisioning.delete_synchronized_group_selections.0"
    client = get_client(test_id)
    client.connections.directory_provisioning.delete_synchronized_group_selections(
        id="id",
        groups=[
            SynchronizedGroupSelectionId(
                id="id",
            )
        ],
    )
    verify_request_count(test_id, "DELETE", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_delete_synchronized_group_selections_throws_bad_request_error() -> None:
    """Test deleteSynchronizedGroupSelections endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.directory_provisioning.delete_synchronized_group_selections.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.directory_provisioning.delete_synchronized_group_selections(
            id="id",
            groups=[
                SynchronizedGroupSelectionId(
                    id="x",
                ),
                SynchronizedGroupSelectionId(
                    id="x",
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_delete_synchronized_group_selections_throws_unauthorized_error() -> None:
    """Test deleteSynchronizedGroupSelections endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.directory_provisioning.delete_synchronized_group_selections.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.directory_provisioning.delete_synchronized_group_selections(
            id="id",
            groups=[
                SynchronizedGroupSelectionId(
                    id="x",
                ),
                SynchronizedGroupSelectionId(
                    id="x",
                ),
            ],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_delete_synchronized_group_selections_throws_forbidden_error() -> None:
    """Test deleteSynchronizedGroupSelections endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.directory_provisioning.delete_synchronized_group_selections.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.directory_provisioning.delete_synchronized_group_selections(
            id="id",
            groups=[
                SynchronizedGroupSelectionId(
                    id="x",
                ),
                SynchronizedGroupSelectionId(
                    id="x",
                ),
            ],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_delete_synchronized_group_selections_throws_not_found_error() -> None:
    """Test deleteSynchronizedGroupSelections endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.directory_provisioning.delete_synchronized_group_selections.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.directory_provisioning.delete_synchronized_group_selections(
            id="id",
            groups=[
                SynchronizedGroupSelectionId(
                    id="x",
                ),
                SynchronizedGroupSelectionId(
                    id="x",
                ),
            ],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/directory-provisioning/synchronized-groups", None, 1)


def test_connections_directoryProvisioning_delete_synchronized_group_selections_throws_too_many_requests_error() -> (
    None
):
    """Test deleteSynchronizedGroupSelections endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "connections.directory_provisioning.delete_synchronized_group_selections.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.connections.directory_provisioning.delete_synchronized_group_selections(
            id="id",
            groups=[
                SynchronizedGroupSelectionId(
                    id="x",
                ),
                SynchronizedGroupSelectionId(
                    id="x",
                ),
            ],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/connections/id/directory-provisioning/synchronized-groups", None, 1)
