import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    PaymentRequiredError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_branding_templates_get_universal_login() -> None:
    """Test getUniversalLogin endpoint with WireMock"""
    test_id = "branding.templates.get_universal_login.0"
    client = get_client(test_id)
    client.branding.templates.get_universal_login()
    verify_request_count(test_id, "GET", "/branding/templates/universal-login", None, 1)


def test_branding_templates_get_universal_login_throws_unauthorized_error() -> None:
    """Test getUniversalLogin endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.templates.get_universal_login.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.templates.get_universal_login()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/templates/universal-login", None, 1)


def test_branding_templates_get_universal_login_throws_payment_required_error() -> None:
    """Test getUniversalLogin endpoint error response (PaymentRequiredError) with WireMock"""
    test_id = "branding.templates.get_universal_login.2"
    client = get_client(test_id)
    with pytest.raises(PaymentRequiredError) as exc_info:
        client.branding.templates.get_universal_login()
    assert exc_info.value.status_code == 402
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/templates/universal-login", None, 1)


def test_branding_templates_get_universal_login_throws_forbidden_error() -> None:
    """Test getUniversalLogin endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.templates.get_universal_login.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.templates.get_universal_login()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/templates/universal-login", None, 1)


def test_branding_templates_get_universal_login_throws_not_found_error() -> None:
    """Test getUniversalLogin endpoint error response (NotFoundError) with WireMock"""
    test_id = "branding.templates.get_universal_login.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.branding.templates.get_universal_login()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/templates/universal-login", None, 1)


def test_branding_templates_get_universal_login_throws_too_many_requests_error() -> None:
    """Test getUniversalLogin endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.templates.get_universal_login.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.templates.get_universal_login()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/templates/universal-login", None, 1)


def test_branding_templates_update_universal_login() -> None:
    """Test updateUniversalLogin endpoint with WireMock"""
    test_id = "branding.templates.update_universal_login.0"
    client = get_client(test_id)
    client.branding.templates.update_universal_login(
        request="string",
    )
    verify_request_count(test_id, "PUT", "/branding/templates/universal-login", None, 1)


def test_branding_templates_update_universal_login_throws_bad_request_error() -> None:
    """Test updateUniversalLogin endpoint error response (BadRequestError) with WireMock"""
    test_id = "branding.templates.update_universal_login.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.branding.templates.update_universal_login(
            request="string",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/branding/templates/universal-login", None, 1)


def test_branding_templates_update_universal_login_throws_unauthorized_error() -> None:
    """Test updateUniversalLogin endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.templates.update_universal_login.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.templates.update_universal_login(
            request="string",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/branding/templates/universal-login", None, 1)


def test_branding_templates_update_universal_login_throws_payment_required_error() -> None:
    """Test updateUniversalLogin endpoint error response (PaymentRequiredError) with WireMock"""
    test_id = "branding.templates.update_universal_login.3"
    client = get_client(test_id)
    with pytest.raises(PaymentRequiredError) as exc_info:
        client.branding.templates.update_universal_login(
            request="string",
        )
    assert exc_info.value.status_code == 402
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/branding/templates/universal-login", None, 1)


def test_branding_templates_update_universal_login_throws_forbidden_error() -> None:
    """Test updateUniversalLogin endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.templates.update_universal_login.4"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.templates.update_universal_login(
            request="string",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/branding/templates/universal-login", None, 1)


def test_branding_templates_update_universal_login_throws_conflict_error() -> None:
    """Test updateUniversalLogin endpoint error response (ConflictError) with WireMock"""
    test_id = "branding.templates.update_universal_login.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.branding.templates.update_universal_login(
            request="string",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/branding/templates/universal-login", None, 1)


def test_branding_templates_update_universal_login_throws_too_many_requests_error() -> None:
    """Test updateUniversalLogin endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.templates.update_universal_login.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.templates.update_universal_login(
            request="string",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/branding/templates/universal-login", None, 1)


def test_branding_templates_delete_universal_login() -> None:
    """Test deleteUniversalLogin endpoint with WireMock"""
    test_id = "branding.templates.delete_universal_login.0"
    client = get_client(test_id)
    client.branding.templates.delete_universal_login()
    verify_request_count(test_id, "DELETE", "/branding/templates/universal-login", None, 1)


def test_branding_templates_delete_universal_login_throws_unauthorized_error() -> None:
    """Test deleteUniversalLogin endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.templates.delete_universal_login.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.templates.delete_universal_login()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/branding/templates/universal-login", None, 1)


def test_branding_templates_delete_universal_login_throws_payment_required_error() -> None:
    """Test deleteUniversalLogin endpoint error response (PaymentRequiredError) with WireMock"""
    test_id = "branding.templates.delete_universal_login.2"
    client = get_client(test_id)
    with pytest.raises(PaymentRequiredError) as exc_info:
        client.branding.templates.delete_universal_login()
    assert exc_info.value.status_code == 402
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/branding/templates/universal-login", None, 1)


def test_branding_templates_delete_universal_login_throws_forbidden_error() -> None:
    """Test deleteUniversalLogin endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.templates.delete_universal_login.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.templates.delete_universal_login()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/branding/templates/universal-login", None, 1)


def test_branding_templates_delete_universal_login_throws_too_many_requests_error() -> None:
    """Test deleteUniversalLogin endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.templates.delete_universal_login.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.templates.delete_universal_login()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/branding/templates/universal-login", None, 1)
