import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    FeatureFlagConfigParam,
    ForbiddenError,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_experimentation_featureFlags_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "experimentation.feature_flags.list_.0"
    client = get_client(test_id)
    client.experimentation.feature_flags.list(
        from_="from",
        take=1,
        type="auth0",
        status="draft",
    )
    verify_request_count(
        test_id,
        "GET",
        "/experimentation/feature-flags",
        {"from": "from", "take": "1", "type": "auth0", "status": "draft"},
        1,
    )


def test_experimentation_featureFlags_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "experimentation.feature_flags.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.experimentation.feature_flags.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/feature-flags", None, 1)


def test_experimentation_featureFlags_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "experimentation.feature_flags.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.experimentation.feature_flags.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/feature-flags", None, 1)


def test_experimentation_featureFlags_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.feature_flags.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.feature_flags.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/feature-flags", None, 1)


def test_experimentation_featureFlags_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.feature_flags.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.feature_flags.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/feature-flags", None, 1)


def test_experimentation_featureFlags_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "experimentation.feature_flags.create.0"
    client = get_client(test_id)
    client.experimentation.feature_flags.create(
        name="name",
        parameters={},
    )
    verify_request_count(test_id, "POST", "/experimentation/feature-flags", None, 1)


def test_experimentation_featureFlags_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "experimentation.feature_flags.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.experimentation.feature_flags.create(
            name="foo",
            parameters={
                "parameters": FeatureFlagConfigParam(
                    type="string",
                    value={"key": "value"},
                )
            },
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/feature-flags", None, 1)


def test_experimentation_featureFlags_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "experimentation.feature_flags.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.experimentation.feature_flags.create(
            name="foo",
            parameters={
                "parameters": FeatureFlagConfigParam(
                    type="string",
                    value={"key": "value"},
                )
            },
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/feature-flags", None, 1)


def test_experimentation_featureFlags_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.feature_flags.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.feature_flags.create(
            name="foo",
            parameters={
                "parameters": FeatureFlagConfigParam(
                    type="string",
                    value={"key": "value"},
                )
            },
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/feature-flags", None, 1)


def test_experimentation_featureFlags_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "experimentation.feature_flags.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.experimentation.feature_flags.create(
            name="foo",
            parameters={
                "parameters": FeatureFlagConfigParam(
                    type="string",
                    value={"key": "value"},
                )
            },
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/feature-flags", None, 1)


def test_experimentation_featureFlags_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.feature_flags.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.feature_flags.create(
            name="foo",
            parameters={
                "parameters": FeatureFlagConfigParam(
                    type="string",
                    value={"key": "value"},
                )
            },
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/feature-flags", None, 1)


def test_experimentation_featureFlags_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "experimentation.feature_flags.get.0"
    client = get_client(test_id)
    client.experimentation.feature_flags.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/experimentation/feature-flags/id", None, 1)


def test_experimentation_featureFlags_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "experimentation.feature_flags.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.experimentation.feature_flags.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/feature-flags/id", None, 1)


def test_experimentation_featureFlags_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.feature_flags.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.feature_flags.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/feature-flags/id", None, 1)


def test_experimentation_featureFlags_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "experimentation.feature_flags.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.experimentation.feature_flags.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/feature-flags/id", None, 1)


def test_experimentation_featureFlags_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.feature_flags.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.feature_flags.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/feature-flags/id", None, 1)


def test_experimentation_featureFlags_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "experimentation.feature_flags.delete.0"
    client = get_client(test_id)
    client.experimentation.feature_flags.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/experimentation/feature-flags/id", None, 1)


def test_experimentation_featureFlags_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.feature_flags.delete.1"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.feature_flags.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/experimentation/feature-flags/id", None, 1)


def test_experimentation_featureFlags_delete_throws_conflict_error() -> None:
    """Test delete endpoint error response (ConflictError) with WireMock"""
    test_id = "experimentation.feature_flags.delete.2"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.experimentation.feature_flags.delete(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/experimentation/feature-flags/id", None, 1)


def test_experimentation_featureFlags_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.feature_flags.delete.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.feature_flags.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/experimentation/feature-flags/id", None, 1)


def test_experimentation_featureFlags_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "experimentation.feature_flags.update.0"
    client = get_client(test_id)
    client.experimentation.feature_flags.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/experimentation/feature-flags/id", None, 1)


def test_experimentation_featureFlags_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "experimentation.feature_flags.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.experimentation.feature_flags.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/feature-flags/id", None, 1)


def test_experimentation_featureFlags_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "experimentation.feature_flags.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.experimentation.feature_flags.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/feature-flags/id", None, 1)


def test_experimentation_featureFlags_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.feature_flags.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.feature_flags.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/feature-flags/id", None, 1)


def test_experimentation_featureFlags_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "experimentation.feature_flags.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.experimentation.feature_flags.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/feature-flags/id", None, 1)


def test_experimentation_featureFlags_update_throws_conflict_error() -> None:
    """Test update endpoint error response (ConflictError) with WireMock"""
    test_id = "experimentation.feature_flags.update.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.experimentation.feature_flags.update(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/feature-flags/id", None, 1)


def test_experimentation_featureFlags_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.feature_flags.update.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.feature_flags.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/feature-flags/id", None, 1)
