import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    SegmentRule,
    TooManyRequestsError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_experimentation_segments_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "experimentation.segments.list_.0"
    client = get_client(test_id)
    client.experimentation.segments.list(
        from_="from",
        take=1,
        type="auth0",
        status="active",
    )
    verify_request_count(
        test_id,
        "GET",
        "/experimentation/segments",
        {"from": "from", "take": "1", "type": "auth0", "status": "active"},
        1,
    )


def test_experimentation_segments_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "experimentation.segments.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.experimentation.segments.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/segments", None, 1)


def test_experimentation_segments_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "experimentation.segments.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.experimentation.segments.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/segments", None, 1)


def test_experimentation_segments_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.segments.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.segments.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/segments", None, 1)


def test_experimentation_segments_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.segments.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.segments.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/segments", None, 1)


def test_experimentation_segments_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "experimentation.segments.create.0"
    client = get_client(test_id)
    client.experimentation.segments.create(
        name="name",
        rules=[SegmentRule()],
    )
    verify_request_count(test_id, "POST", "/experimentation/segments", None, 1)


def test_experimentation_segments_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "experimentation.segments.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.experimentation.segments.create(
            name="foo",
            rules=[SegmentRule(), SegmentRule()],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/segments", None, 1)


def test_experimentation_segments_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "experimentation.segments.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.experimentation.segments.create(
            name="foo",
            rules=[SegmentRule(), SegmentRule()],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/segments", None, 1)


def test_experimentation_segments_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.segments.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.segments.create(
            name="foo",
            rules=[SegmentRule(), SegmentRule()],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/segments", None, 1)


def test_experimentation_segments_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "experimentation.segments.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.experimentation.segments.create(
            name="foo",
            rules=[SegmentRule(), SegmentRule()],
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/segments", None, 1)


def test_experimentation_segments_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "experimentation.segments.create.5"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.experimentation.segments.create(
            name="foo",
            rules=[SegmentRule(), SegmentRule()],
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/segments", None, 1)


def test_experimentation_segments_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.segments.create.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.segments.create(
            name="foo",
            rules=[SegmentRule(), SegmentRule()],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/experimentation/segments", None, 1)


def test_experimentation_segments_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "experimentation.segments.get.0"
    client = get_client(test_id)
    client.experimentation.segments.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/experimentation/segments/id", None, 1)


def test_experimentation_segments_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "experimentation.segments.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.experimentation.segments.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/segments/id", None, 1)


def test_experimentation_segments_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.segments.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.segments.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/segments/id", None, 1)


def test_experimentation_segments_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "experimentation.segments.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.experimentation.segments.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/segments/id", None, 1)


def test_experimentation_segments_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.segments.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.segments.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/experimentation/segments/id", None, 1)


def test_experimentation_segments_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "experimentation.segments.delete.0"
    client = get_client(test_id)
    client.experimentation.segments.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/experimentation/segments/id", None, 1)


def test_experimentation_segments_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.segments.delete.1"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.segments.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/experimentation/segments/id", None, 1)


def test_experimentation_segments_delete_throws_conflict_error() -> None:
    """Test delete endpoint error response (ConflictError) with WireMock"""
    test_id = "experimentation.segments.delete.2"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.experimentation.segments.delete(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/experimentation/segments/id", None, 1)


def test_experimentation_segments_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.segments.delete.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.segments.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/experimentation/segments/id", None, 1)


def test_experimentation_segments_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "experimentation.segments.update.0"
    client = get_client(test_id)
    client.experimentation.segments.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/experimentation/segments/id", None, 1)


def test_experimentation_segments_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "experimentation.segments.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.experimentation.segments.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/segments/id", None, 1)


def test_experimentation_segments_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "experimentation.segments.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.experimentation.segments.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/segments/id", None, 1)


def test_experimentation_segments_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "experimentation.segments.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.experimentation.segments.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/segments/id", None, 1)


def test_experimentation_segments_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "experimentation.segments.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.experimentation.segments.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/segments/id", None, 1)


def test_experimentation_segments_update_throws_conflict_error() -> None:
    """Test update endpoint error response (ConflictError) with WireMock"""
    test_id = "experimentation.segments.update.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.experimentation.segments.update(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/segments/id", None, 1)


def test_experimentation_segments_update_throws_unprocessable_entity_error() -> None:
    """Test update endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "experimentation.segments.update.6"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.experimentation.segments.update(
            id="id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/segments/id", None, 1)


def test_experimentation_segments_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "experimentation.segments.update.7"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.experimentation.segments.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/experimentation/segments/id", None, 1)
