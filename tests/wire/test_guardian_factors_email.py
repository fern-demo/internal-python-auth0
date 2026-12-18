import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_guardian_factors_email_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "guardian.factors.email.get.0"
    client = get_client(test_id)
    client.guardian.factors.email.get()
    verify_request_count(test_id, "GET", "/guardian/factors/email/settings", None, 1)


def test_guardian_factors_email_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.email.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.email.get()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/email/settings", None, 1)


def test_guardian_factors_email_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.email.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.email.get()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/email/settings", None, 1)


def test_guardian_factors_email_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "guardian.factors.email.get.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.guardian.factors.email.get()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/email/settings", None, 1)


def test_guardian_factors_email_set_() -> None:
    """Test set endpoint with WireMock"""
    test_id = "guardian.factors.email.set_.0"
    client = get_client(test_id)
    client.guardian.factors.email.set(
        otp_length=1,
        otp_expiration_time=1,
    )
    verify_request_count(test_id, "PUT", "/guardian/factors/email/settings", None, 1)


def test_guardian_factors_email_set__throws_bad_request_error() -> None:
    """Test set endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.email.set_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.email.set(
            otp_length=10,
            otp_expiration_time=3600,
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/email/settings", None, 1)


def test_guardian_factors_email_set__throws_unauthorized_error() -> None:
    """Test set endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.email.set_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.email.set(
            otp_length=10,
            otp_expiration_time=3600,
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/email/settings", None, 1)


def test_guardian_factors_email_set__throws_forbidden_error() -> None:
    """Test set endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.email.set_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.email.set(
            otp_length=10,
            otp_expiration_time=3600,
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/email/settings", None, 1)


def test_guardian_factors_email_set__throws_too_many_requests_error() -> None:
    """Test set endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "guardian.factors.email.set_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.guardian.factors.email.set(
            otp_length=10,
            otp_expiration_time=3600,
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/email/settings", None, 1)
