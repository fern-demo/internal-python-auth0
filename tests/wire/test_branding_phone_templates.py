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


def test_branding_phone_templates_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "branding.phone.templates.list_.0"
    client = get_client(test_id)
    client.branding.phone.templates.list(
        disabled=True,
    )
    verify_request_count(test_id, "GET", "/branding/phone/templates", {"disabled": "true"}, 1)


def test_branding_phone_templates_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "branding.phone.templates.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.branding.phone.templates.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/phone/templates", None, 1)


def test_branding_phone_templates_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.phone.templates.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.phone.templates.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/phone/templates", None, 1)


def test_branding_phone_templates_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.phone.templates.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.phone.templates.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/phone/templates", None, 1)


def test_branding_phone_templates_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.phone.templates.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.phone.templates.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/phone/templates", None, 1)


def test_branding_phone_templates_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "branding.phone.templates.create.0"
    client = get_client(test_id)
    client.branding.phone.templates.create()
    verify_request_count(test_id, "POST", "/branding/phone/templates", None, 1)


def test_branding_phone_templates_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "branding.phone.templates.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.branding.phone.templates.create()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/templates", None, 1)


def test_branding_phone_templates_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.phone.templates.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.phone.templates.create()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/templates", None, 1)


def test_branding_phone_templates_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.phone.templates.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.phone.templates.create()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/templates", None, 1)


def test_branding_phone_templates_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "branding.phone.templates.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.branding.phone.templates.create()
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/templates", None, 1)


def test_branding_phone_templates_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.phone.templates.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.phone.templates.create()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/templates", None, 1)


def test_branding_phone_templates_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "branding.phone.templates.get.0"
    client = get_client(test_id)
    client.branding.phone.templates.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/branding/phone/templates/id", None, 1)


def test_branding_phone_templates_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "branding.phone.templates.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.branding.phone.templates.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/phone/templates/id", None, 1)


def test_branding_phone_templates_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.phone.templates.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.phone.templates.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/phone/templates/id", None, 1)


def test_branding_phone_templates_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.phone.templates.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.phone.templates.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/phone/templates/id", None, 1)


def test_branding_phone_templates_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "branding.phone.templates.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.branding.phone.templates.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/phone/templates/id", None, 1)


def test_branding_phone_templates_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.phone.templates.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.phone.templates.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/phone/templates/id", None, 1)


def test_branding_phone_templates_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "branding.phone.templates.delete.0"
    client = get_client(test_id)
    client.branding.phone.templates.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/branding/phone/templates/id", None, 1)


def test_branding_phone_templates_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "branding.phone.templates.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.branding.phone.templates.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/branding/phone/templates/id", None, 1)


def test_branding_phone_templates_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.phone.templates.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.phone.templates.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/branding/phone/templates/id", None, 1)


def test_branding_phone_templates_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.phone.templates.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.phone.templates.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/branding/phone/templates/id", None, 1)


def test_branding_phone_templates_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "branding.phone.templates.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.branding.phone.templates.delete(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/branding/phone/templates/id", None, 1)


def test_branding_phone_templates_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.phone.templates.delete.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.phone.templates.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/branding/phone/templates/id", None, 1)


def test_branding_phone_templates_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "branding.phone.templates.update.0"
    client = get_client(test_id)
    client.branding.phone.templates.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/branding/phone/templates/id", None, 1)


def test_branding_phone_templates_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "branding.phone.templates.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.branding.phone.templates.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/phone/templates/id", None, 1)


def test_branding_phone_templates_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.phone.templates.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.phone.templates.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/phone/templates/id", None, 1)


def test_branding_phone_templates_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.phone.templates.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.phone.templates.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/phone/templates/id", None, 1)


def test_branding_phone_templates_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "branding.phone.templates.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.branding.phone.templates.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/phone/templates/id", None, 1)


def test_branding_phone_templates_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.phone.templates.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.phone.templates.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/phone/templates/id", None, 1)


def test_branding_phone_templates_reset() -> None:
    """Test reset endpoint with WireMock"""
    test_id = "branding.phone.templates.reset.0"
    client = get_client(test_id)
    client.branding.phone.templates.reset(
        id="id",
        request={"key": "value"},
    )
    verify_request_count(test_id, "PATCH", "/branding/phone/templates/id/reset", None, 1)


def test_branding_phone_templates_reset_throws_bad_request_error() -> None:
    """Test reset endpoint error response (BadRequestError) with WireMock"""
    test_id = "branding.phone.templates.reset.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.branding.phone.templates.reset(
            id="id",
            request={"key": "value"},
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/phone/templates/id/reset", None, 1)


def test_branding_phone_templates_reset_throws_unauthorized_error() -> None:
    """Test reset endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.phone.templates.reset.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.phone.templates.reset(
            id="id",
            request={"key": "value"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/phone/templates/id/reset", None, 1)


def test_branding_phone_templates_reset_throws_forbidden_error() -> None:
    """Test reset endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.phone.templates.reset.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.phone.templates.reset(
            id="id",
            request={"key": "value"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/phone/templates/id/reset", None, 1)


def test_branding_phone_templates_reset_throws_too_many_requests_error() -> None:
    """Test reset endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.phone.templates.reset.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.phone.templates.reset(
            id="id",
            request={"key": "value"},
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/phone/templates/id/reset", None, 1)


def test_branding_phone_templates_test() -> None:
    """Test test endpoint with WireMock"""
    test_id = "branding.phone.templates.test.0"
    client = get_client(test_id)
    client.branding.phone.templates.test(
        id="id",
        to="to",
    )
    verify_request_count(test_id, "POST", "/branding/phone/templates/id/try", None, 1)


def test_branding_phone_templates_test_throws_bad_request_error() -> None:
    """Test test endpoint error response (BadRequestError) with WireMock"""
    test_id = "branding.phone.templates.test.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.branding.phone.templates.test(
            id="id",
            to="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/templates/id/try", None, 1)


def test_branding_phone_templates_test_throws_unauthorized_error() -> None:
    """Test test endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.phone.templates.test.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.phone.templates.test(
            id="id",
            to="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/templates/id/try", None, 1)


def test_branding_phone_templates_test_throws_forbidden_error() -> None:
    """Test test endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.phone.templates.test.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.phone.templates.test(
            id="id",
            to="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/templates/id/try", None, 1)


def test_branding_phone_templates_test_throws_not_found_error() -> None:
    """Test test endpoint error response (NotFoundError) with WireMock"""
    test_id = "branding.phone.templates.test.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.branding.phone.templates.test(
            id="id",
            to="x",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/templates/id/try", None, 1)


def test_branding_phone_templates_test_throws_too_many_requests_error() -> None:
    """Test test endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.phone.templates.test.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.phone.templates.test(
            id="id",
            to="x",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/templates/id/try", None, 1)
