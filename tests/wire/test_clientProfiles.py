import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ClientProfileApplyPolicy,
    ClientProfileClientConfiguration,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_clientProfiles_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "client_profiles.list_.0"
    client = get_client(test_id)
    client.client_profiles.list(
        from_="from",
        take=1,
    )
    verify_request_count(test_id, "GET", "/client-profiles", {"from": "from", "take": "1"}, 1)


def test_clientProfiles_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "client_profiles.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.client_profiles.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-profiles", None, 1)


def test_clientProfiles_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "client_profiles.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.client_profiles.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-profiles", None, 1)


def test_clientProfiles_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "client_profiles.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.client_profiles.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-profiles", None, 1)


def test_clientProfiles_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "client_profiles.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.client_profiles.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-profiles", None, 1)


def test_clientProfiles_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "client_profiles.create.0"
    client = get_client(test_id)
    client.client_profiles.create(
        name="name",
        client_configuration=ClientProfileClientConfiguration(),
        apply_policy=ClientProfileApplyPolicy(
            external_metadata_type="cimd",
            external_metadata_created_by="client",
        ),
    )
    verify_request_count(test_id, "POST", "/client-profiles", None, 1)


def test_clientProfiles_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "client_profiles.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.client_profiles.create(
            name="x",
            client_configuration=ClientProfileClientConfiguration(),
            apply_policy=ClientProfileApplyPolicy(
                external_metadata_type="cimd",
                external_metadata_created_by="client",
            ),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/client-profiles", None, 1)


def test_clientProfiles_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "client_profiles.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.client_profiles.create(
            name="x",
            client_configuration=ClientProfileClientConfiguration(),
            apply_policy=ClientProfileApplyPolicy(
                external_metadata_type="cimd",
                external_metadata_created_by="client",
            ),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/client-profiles", None, 1)


def test_clientProfiles_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "client_profiles.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.client_profiles.create(
            name="x",
            client_configuration=ClientProfileClientConfiguration(),
            apply_policy=ClientProfileApplyPolicy(
                external_metadata_type="cimd",
                external_metadata_created_by="client",
            ),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/client-profiles", None, 1)


def test_clientProfiles_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "client_profiles.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.client_profiles.create(
            name="x",
            client_configuration=ClientProfileClientConfiguration(),
            apply_policy=ClientProfileApplyPolicy(
                external_metadata_type="cimd",
                external_metadata_created_by="client",
            ),
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/client-profiles", None, 1)


def test_clientProfiles_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "client_profiles.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.client_profiles.create(
            name="x",
            client_configuration=ClientProfileClientConfiguration(),
            apply_policy=ClientProfileApplyPolicy(
                external_metadata_type="cimd",
                external_metadata_created_by="client",
            ),
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/client-profiles", None, 1)


def test_clientProfiles_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "client_profiles.get.0"
    client = get_client(test_id)
    client.client_profiles.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/client-profiles/id", None, 1)


def test_clientProfiles_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "client_profiles.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.client_profiles.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-profiles/id", None, 1)


def test_clientProfiles_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "client_profiles.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.client_profiles.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-profiles/id", None, 1)


def test_clientProfiles_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "client_profiles.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.client_profiles.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-profiles/id", None, 1)


def test_clientProfiles_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "client_profiles.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.client_profiles.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-profiles/id", None, 1)


def test_clientProfiles_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "client_profiles.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.client_profiles.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/client-profiles/id", None, 1)


def test_clientProfiles_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "client_profiles.delete.0"
    client = get_client(test_id)
    client.client_profiles.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/client-profiles/id", None, 1)


def test_clientProfiles_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "client_profiles.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.client_profiles.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/client-profiles/id", None, 1)


def test_clientProfiles_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "client_profiles.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.client_profiles.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/client-profiles/id", None, 1)


def test_clientProfiles_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "client_profiles.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.client_profiles.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/client-profiles/id", None, 1)


def test_clientProfiles_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "client_profiles.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.client_profiles.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/client-profiles/id", None, 1)


def test_clientProfiles_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "client_profiles.update.0"
    client = get_client(test_id)
    client.client_profiles.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/client-profiles/id", None, 1)


def test_clientProfiles_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "client_profiles.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.client_profiles.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/client-profiles/id", None, 1)


def test_clientProfiles_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "client_profiles.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.client_profiles.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/client-profiles/id", None, 1)


def test_clientProfiles_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "client_profiles.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.client_profiles.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/client-profiles/id", None, 1)


def test_clientProfiles_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "client_profiles.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.client_profiles.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/client-profiles/id", None, 1)


def test_clientProfiles_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "client_profiles.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.client_profiles.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/client-profiles/id", None, 1)
