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


def test_experimentation_featureFlags_variations_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "experimentation.feature_flags.variations.list_.0"
    client = get_client(test_id)
    client.experimentation.feature_flags.variations.list(
        id="id",
    )
    verify_request_count(test_id, "GET", "/experimentation/feature-flags/id/variations", None, 1)


def test_experimentation_featureFlags_variations_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.experimentation.feature_flags.variations.list(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/feature-flags/id/variations", None, 1)


def test_experimentation_featureFlags_variations_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.experimentation.feature_flags.variations.list(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/feature-flags/id/variations", None, 1)


def test_experimentation_featureFlags_variations_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.feature_flags.variations.list(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/feature-flags/id/variations", None, 1)


def test_experimentation_featureFlags_variations_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.experimentation.feature_flags.variations.list(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/feature-flags/id/variations", None, 1)


def test_experimentation_featureFlags_variations_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.list_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.feature_flags.variations.list(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/feature-flags/id/variations", None, 1)


def test_experimentation_featureFlags_variations_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "experimentation.feature_flags.variations.create.0"
    client = get_client(test_id)
    client.experimentation.feature_flags.variations.create(
        id="id",
        name="name",
        overrides={"key": "value"},
    )
    verify_request_count(test_id, "POST", "/experimentation/feature-flags/id/variations", None, 1)


def test_experimentation_featureFlags_variations_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.experimentation.feature_flags.variations.create(
            id="id",
            name="foo",
            overrides={"overrides": {"key": "value"}},
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/feature-flags/id/variations", None, 1)


def test_experimentation_featureFlags_variations_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.experimentation.feature_flags.variations.create(
            id="id",
            name="foo",
            overrides={"overrides": {"key": "value"}},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/feature-flags/id/variations", None, 1)


def test_experimentation_featureFlags_variations_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.feature_flags.variations.create(
            id="id",
            name="foo",
            overrides={"overrides": {"key": "value"}},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/feature-flags/id/variations", None, 1)


def test_experimentation_featureFlags_variations_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.experimentation.feature_flags.variations.create(
            id="id",
            name="foo",
            overrides={"overrides": {"key": "value"}},
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/feature-flags/id/variations", None, 1)


def test_experimentation_featureFlags_variations_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.create.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.experimentation.feature_flags.variations.create(
            id="id",
            name="foo",
            overrides={"overrides": {"key": "value"}},
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/feature-flags/id/variations", None, 1)


def test_experimentation_featureFlags_variations_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.create.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.feature_flags.variations.create(
            id="id",
            name="foo",
            overrides={"overrides": {"key": "value"}},
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/feature-flags/id/variations", None, 1)


def test_experimentation_featureFlags_variations_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "experimentation.feature_flags.variations.get.0"
    client = get_client(test_id)
    client.experimentation.feature_flags.variations.get(
        id="id",
        vid="vid",
    )
    verify_request_count(test_id, "GET", "/experimentation/feature-flags/id/variations/vid", None, 1)


def test_experimentation_featureFlags_variations_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.experimentation.feature_flags.variations.get(
            id="id",
            vid="vid",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/feature-flags/id/variations/vid", None, 1)


def test_experimentation_featureFlags_variations_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.feature_flags.variations.get(
            id="id",
            vid="vid",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/feature-flags/id/variations/vid", None, 1)


def test_experimentation_featureFlags_variations_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.experimentation.feature_flags.variations.get(
            id="id",
            vid="vid",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/feature-flags/id/variations/vid", None, 1)


def test_experimentation_featureFlags_variations_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.feature_flags.variations.get(
            id="id",
            vid="vid",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/feature-flags/id/variations/vid", None, 1)


def test_experimentation_featureFlags_variations_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "experimentation.feature_flags.variations.delete.0"
    client = get_client(test_id)
    client.experimentation.feature_flags.variations.delete(
        id="id",
        vid="vid",
    )
    verify_request_count(test_id, "DELETE", "/experimentation/feature-flags/id/variations/vid", None, 1)


def test_experimentation_featureFlags_variations_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.delete.1"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.feature_flags.variations.delete(
            id="id",
            vid="vid",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/experimentation/feature-flags/id/variations/vid", None, 1)


def test_experimentation_featureFlags_variations_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.delete.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.experimentation.feature_flags.variations.delete(
            id="id",
            vid="vid",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/experimentation/feature-flags/id/variations/vid", None, 1)


def test_experimentation_featureFlags_variations_delete_throws_conflict_error() -> None:
    """Test delete endpoint error response (ConflictError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.delete.3"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.experimentation.feature_flags.variations.delete(
            id="id",
            vid="vid",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/experimentation/feature-flags/id/variations/vid", None, 1)


def test_experimentation_featureFlags_variations_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.feature_flags.variations.delete(
            id="id",
            vid="vid",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/experimentation/feature-flags/id/variations/vid", None, 1)


def test_experimentation_featureFlags_variations_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "experimentation.feature_flags.variations.update.0"
    client = get_client(test_id)
    client.experimentation.feature_flags.variations.update(
        id="id",
        vid="vid",
    )
    verify_request_count(test_id, "PATCH", "/experimentation/feature-flags/id/variations/vid", None, 1)


def test_experimentation_featureFlags_variations_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.experimentation.feature_flags.variations.update(
            id="id",
            vid="vid",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/feature-flags/id/variations/vid", None, 1)


def test_experimentation_featureFlags_variations_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.experimentation.feature_flags.variations.update(
            id="id",
            vid="vid",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/feature-flags/id/variations/vid", None, 1)


def test_experimentation_featureFlags_variations_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.feature_flags.variations.update(
            id="id",
            vid="vid",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/feature-flags/id/variations/vid", None, 1)


def test_experimentation_featureFlags_variations_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.experimentation.feature_flags.variations.update(
            id="id",
            vid="vid",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/feature-flags/id/variations/vid", None, 1)


def test_experimentation_featureFlags_variations_update_throws_conflict_error() -> None:
    """Test update endpoint error response (ConflictError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.update.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.experimentation.feature_flags.variations.update(
            id="id",
            vid="vid",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/feature-flags/id/variations/vid", None, 1)


def test_experimentation_featureFlags_variations_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.feature_flags.variations.update.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.feature_flags.variations.update(
            id="id",
            vid="vid",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/feature-flags/id/variations/vid", None, 1)
