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


def test_emailTemplates_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "email_templates.create.0"
    client = get_client(test_id)
    client.email_templates.create(
        template="verify_email",
        body=None,
        from_=None,
        subject=None,
        syntax=None,
        enabled=None,
    )
    verify_request_count(test_id, "POST", "/email-templates", None, 1)


def test_emailTemplates_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "email_templates.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.email_templates.create(
            template="verify_email",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/email-templates", None, 1)


def test_emailTemplates_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "email_templates.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.email_templates.create(
            template="verify_email",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/email-templates", None, 1)


def test_emailTemplates_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "email_templates.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.email_templates.create(
            template="verify_email",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/email-templates", None, 1)


def test_emailTemplates_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "email_templates.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.email_templates.create(
            template="verify_email",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/email-templates", None, 1)


def test_emailTemplates_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "email_templates.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.email_templates.create(
            template="verify_email",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/email-templates", None, 1)


def test_emailTemplates_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "email_templates.get.0"
    client = get_client(test_id)
    client.email_templates.get(
        template_name="verify_email",
    )
    verify_request_count(test_id, "GET", "/email-templates/verify_email", None, 1)


def test_emailTemplates_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "email_templates.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.email_templates.get(
            template_name="verify_email",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/email-templates/verify_email", None, 1)


def test_emailTemplates_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "email_templates.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.email_templates.get(
            template_name="verify_email",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/email-templates/verify_email", None, 1)


def test_emailTemplates_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "email_templates.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.email_templates.get(
            template_name="verify_email",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/email-templates/verify_email", None, 1)


def test_emailTemplates_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "email_templates.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.email_templates.get(
            template_name="verify_email",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/email-templates/verify_email", None, 1)


def test_emailTemplates_set_() -> None:
    """Test set endpoint with WireMock"""
    test_id = "email_templates.set_.0"
    client = get_client(test_id)
    client.email_templates.set(
        template_name="verify_email",
        template="verify_email",
        body=None,
        from_=None,
        subject=None,
        syntax=None,
        enabled=None,
    )
    verify_request_count(test_id, "PUT", "/email-templates/verify_email", None, 1)


def test_emailTemplates_set__throws_bad_request_error() -> None:
    """Test set endpoint error response (BadRequestError) with WireMock"""
    test_id = "email_templates.set_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.email_templates.set(
            template_name="verify_email",
            template="verify_email",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/email-templates/verify_email", None, 1)


def test_emailTemplates_set__throws_unauthorized_error() -> None:
    """Test set endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "email_templates.set_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.email_templates.set(
            template_name="verify_email",
            template="verify_email",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/email-templates/verify_email", None, 1)


def test_emailTemplates_set__throws_forbidden_error() -> None:
    """Test set endpoint error response (ForbiddenError) with WireMock"""
    test_id = "email_templates.set_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.email_templates.set(
            template_name="verify_email",
            template="verify_email",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/email-templates/verify_email", None, 1)


def test_emailTemplates_set__throws_not_found_error() -> None:
    """Test set endpoint error response (NotFoundError) with WireMock"""
    test_id = "email_templates.set_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.email_templates.set(
            template_name="verify_email",
            template="verify_email",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/email-templates/verify_email", None, 1)


def test_emailTemplates_set__throws_too_many_requests_error() -> None:
    """Test set endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "email_templates.set_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.email_templates.set(
            template_name="verify_email",
            template="verify_email",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/email-templates/verify_email", None, 1)


def test_emailTemplates_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "email_templates.update.0"
    client = get_client(test_id)
    client.email_templates.update(
        template_name="verify_email",
    )
    verify_request_count(test_id, "PATCH", "/email-templates/verify_email", None, 1)


def test_emailTemplates_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "email_templates.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.email_templates.update(
            template_name="verify_email",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/email-templates/verify_email", None, 1)


def test_emailTemplates_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "email_templates.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.email_templates.update(
            template_name="verify_email",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/email-templates/verify_email", None, 1)


def test_emailTemplates_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "email_templates.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.email_templates.update(
            template_name="verify_email",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/email-templates/verify_email", None, 1)


def test_emailTemplates_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "email_templates.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.email_templates.update(
            template_name="verify_email",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/email-templates/verify_email", None, 1)


def test_emailTemplates_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "email_templates.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.email_templates.update(
            template_name="verify_email",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/email-templates/verify_email", None, 1)
