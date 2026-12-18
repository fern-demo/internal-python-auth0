import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_experimentation_experiments_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "experimentation.experiments.list_.0"
    client = get_client(test_id)
    client.experimentation.experiments.list(
        from_="from",
        take=1,
        status="draft",
        authentication_flow="authentication_flow",
        feature_flag_id="feature_flag_id",
    )
    verify_request_count(
        test_id,
        "GET",
        "/experimentation/experiments",
        {
            "from": "from",
            "take": "1",
            "status": "draft",
            "authentication_flow": "authentication_flow",
            "feature_flag_id": "feature_flag_id",
        },
        1,
    )


def test_experimentation_experiments_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "experimentation.experiments.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.experimentation.experiments.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/experiments", None, 1)


def test_experimentation_experiments_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "experimentation.experiments.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.experimentation.experiments.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/experiments", None, 1)


def test_experimentation_experiments_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.experiments.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.experiments.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/experiments", None, 1)


def test_experimentation_experiments_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.experiments.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.experiments.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/experiments", None, 1)


def test_experimentation_experiments_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "experimentation.experiments.create.0"
    client = get_client(test_id)
    client.experimentation.experiments.create(
        name="name",
        feature_flag_id="feature_flag_id",
        authentication_flow="authentication",
        allocation_strategy="percentage",
    )
    verify_request_count(test_id, "POST", "/experimentation/experiments", None, 1)


def test_experimentation_experiments_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "experimentation.experiments.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.experimentation.experiments.create(
            name="foo",
            feature_flag_id="feature_flag_id",
            authentication_flow="authentication",
            allocation_strategy="percentage",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/experiments", None, 1)


def test_experimentation_experiments_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "experimentation.experiments.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.experimentation.experiments.create(
            name="foo",
            feature_flag_id="feature_flag_id",
            authentication_flow="authentication",
            allocation_strategy="percentage",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/experiments", None, 1)


def test_experimentation_experiments_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.experiments.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.experiments.create(
            name="foo",
            feature_flag_id="feature_flag_id",
            authentication_flow="authentication",
            allocation_strategy="percentage",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/experiments", None, 1)


def test_experimentation_experiments_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "experimentation.experiments.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.experimentation.experiments.create(
            name="foo",
            feature_flag_id="feature_flag_id",
            authentication_flow="authentication",
            allocation_strategy="percentage",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/experiments", None, 1)


def test_experimentation_experiments_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "experimentation.experiments.create.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.experimentation.experiments.create(
            name="foo",
            feature_flag_id="feature_flag_id",
            authentication_flow="authentication",
            allocation_strategy="percentage",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/experiments", None, 1)


def test_experimentation_experiments_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "experimentation.experiments.create.6"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.experimentation.experiments.create(
            name="foo",
            feature_flag_id="feature_flag_id",
            authentication_flow="authentication",
            allocation_strategy="percentage",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/experiments", None, 1)


def test_experimentation_experiments_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.experiments.create.7"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.experiments.create(
            name="foo",
            feature_flag_id="feature_flag_id",
            authentication_flow="authentication",
            allocation_strategy="percentage",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/experiments", None, 1)


def test_experimentation_experiments_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "experimentation.experiments.get.0"
    client = get_client(test_id)
    client.experimentation.experiments.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/experimentation/experiments/id", None, 1)


def test_experimentation_experiments_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "experimentation.experiments.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.experimentation.experiments.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/experiments/id", None, 1)


def test_experimentation_experiments_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.experiments.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.experiments.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/experiments/id", None, 1)


def test_experimentation_experiments_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "experimentation.experiments.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.experimentation.experiments.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/experiments/id", None, 1)


def test_experimentation_experiments_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.experiments.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.experiments.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/experiments/id", None, 1)


def test_experimentation_experiments_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "experimentation.experiments.delete.0"
    client = get_client(test_id)
    client.experimentation.experiments.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/experimentation/experiments/id", None, 1)


def test_experimentation_experiments_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "experimentation.experiments.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.experimentation.experiments.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/experimentation/experiments/id", None, 1)


def test_experimentation_experiments_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.experiments.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.experiments.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/experimentation/experiments/id", None, 1)


def test_experimentation_experiments_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.experiments.delete.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.experiments.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/experimentation/experiments/id", None, 1)


def test_experimentation_experiments_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "experimentation.experiments.update.0"
    client = get_client(test_id)
    client.experimentation.experiments.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/experimentation/experiments/id", None, 1)


def test_experimentation_experiments_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "experimentation.experiments.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.experimentation.experiments.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/experiments/id", None, 1)


def test_experimentation_experiments_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "experimentation.experiments.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.experimentation.experiments.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/experiments/id", None, 1)


def test_experimentation_experiments_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.experiments.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.experiments.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/experiments/id", None, 1)


def test_experimentation_experiments_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "experimentation.experiments.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.experimentation.experiments.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/experiments/id", None, 1)


def test_experimentation_experiments_update_throws_conflict_error() -> None:
    """Test update endpoint error response (ConflictError) with WireMock"""
    test_id = "experimentation.experiments.update.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.experimentation.experiments.update(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/experiments/id", None, 1)


def test_experimentation_experiments_update_throws_unprocessable_entity_error() -> None:
    """Test update endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "experimentation.experiments.update.6"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.experimentation.experiments.update(
            id="id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/experiments/id", None, 1)


def test_experimentation_experiments_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.experiments.update.7"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.experiments.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/experiments/id", None, 1)


def test_experimentation_experiments_advance_ramp() -> None:
    """Test advanceRamp endpoint with WireMock"""
    test_id = "experimentation.experiments.advance_ramp.0"
    client = get_client(test_id)
    client.experimentation.experiments.advance_ramp(
        id="id",
        target_level=1,
    )
    verify_request_count(test_id, "POST", "/experimentation/experiments/id/advance-ramp", None, 1)


def test_experimentation_experiments_advance_ramp_throws_bad_request_error() -> None:
    """Test advanceRamp endpoint error response (BadRequestError) with WireMock"""
    test_id = "experimentation.experiments.advance_ramp.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.experimentation.experiments.advance_ramp(
            id="id",
            target_level=100,
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/experiments/id/advance-ramp", None, 1)


def test_experimentation_experiments_advance_ramp_throws_unauthorized_error() -> None:
    """Test advanceRamp endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "experimentation.experiments.advance_ramp.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.experimentation.experiments.advance_ramp(
            id="id",
            target_level=100,
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/experiments/id/advance-ramp", None, 1)


def test_experimentation_experiments_advance_ramp_throws_forbidden_error() -> None:
    """Test advanceRamp endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.experiments.advance_ramp.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.experiments.advance_ramp(
            id="id",
            target_level=100,
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/experiments/id/advance-ramp", None, 1)


def test_experimentation_experiments_advance_ramp_throws_not_found_error() -> None:
    """Test advanceRamp endpoint error response (NotFoundError) with WireMock"""
    test_id = "experimentation.experiments.advance_ramp.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.experimentation.experiments.advance_ramp(
            id="id",
            target_level=100,
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/experiments/id/advance-ramp", None, 1)


def test_experimentation_experiments_advance_ramp_throws_conflict_error() -> None:
    """Test advanceRamp endpoint error response (ConflictError) with WireMock"""
    test_id = "experimentation.experiments.advance_ramp.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.experimentation.experiments.advance_ramp(
            id="id",
            target_level=100,
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/experiments/id/advance-ramp", None, 1)


def test_experimentation_experiments_advance_ramp_throws_too_many_requests_error() -> None:
    """Test advanceRamp endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.experiments.advance_ramp.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.experiments.advance_ramp(
            id="id",
            target_level=100,
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/experiments/id/advance-ramp", None, 1)


def test_experimentation_experiments_validate() -> None:
    """Test validate endpoint with WireMock"""
    test_id = "experimentation.experiments.validate.0"
    client = get_client(test_id)
    client.experimentation.experiments.validate(
        id="id",
    )
    verify_request_count(test_id, "POST", "/experimentation/experiments/id/validate", None, 1)


def test_experimentation_experiments_validate_throws_unauthorized_error() -> None:
    """Test validate endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "experimentation.experiments.validate.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.experimentation.experiments.validate(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/experiments/id/validate", None, 1)


def test_experimentation_experiments_validate_throws_forbidden_error() -> None:
    """Test validate endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.experiments.validate.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.experiments.validate(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/experiments/id/validate", None, 1)


def test_experimentation_experiments_validate_throws_not_found_error() -> None:
    """Test validate endpoint error response (NotFoundError) with WireMock"""
    test_id = "experimentation.experiments.validate.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.experimentation.experiments.validate(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/experiments/id/validate", None, 1)


def test_experimentation_experiments_validate_throws_too_many_requests_error() -> None:
    """Test validate endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.experiments.validate.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.experiments.validate(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/experiments/id/validate", None, 1)
