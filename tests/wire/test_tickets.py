import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_tickets_verify_email() -> None:
    """Test verifyEmail endpoint with WireMock"""
    test_id = "tickets.verify_email.0"
    client = get_client(test_id)
    client.tickets.verify_email(
        user_id="user_id",
    )
    verify_request_count(test_id, "POST", "/tickets/email-verification", None, 1)


def test_tickets_verify_email_throws_bad_request_error() -> None:
    """Test verifyEmail endpoint error response (BadRequestError) with WireMock"""
    test_id = "tickets.verify_email.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.tickets.verify_email(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/tickets/email-verification", None, 1)


def test_tickets_verify_email_throws_unauthorized_error() -> None:
    """Test verifyEmail endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "tickets.verify_email.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.tickets.verify_email(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/tickets/email-verification", None, 1)


def test_tickets_verify_email_throws_forbidden_error() -> None:
    """Test verifyEmail endpoint error response (ForbiddenError) with WireMock"""
    test_id = "tickets.verify_email.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.tickets.verify_email(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/tickets/email-verification", None, 1)


def test_tickets_verify_email_throws_not_found_error() -> None:
    """Test verifyEmail endpoint error response (NotFoundError) with WireMock"""
    test_id = "tickets.verify_email.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.tickets.verify_email(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/tickets/email-verification", None, 1)


def test_tickets_verify_email_throws_too_many_requests_error() -> None:
    """Test verifyEmail endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "tickets.verify_email.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.tickets.verify_email(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/tickets/email-verification", None, 1)


def test_tickets_change_password() -> None:
    """Test changePassword endpoint with WireMock"""
    test_id = "tickets.change_password.0"
    client = get_client(test_id)
    client.tickets.change_password()
    verify_request_count(test_id, "POST", "/tickets/password-change", None, 1)


def test_tickets_change_password_throws_bad_request_error() -> None:
    """Test changePassword endpoint error response (BadRequestError) with WireMock"""
    test_id = "tickets.change_password.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.tickets.change_password()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/tickets/password-change", None, 1)


def test_tickets_change_password_throws_unauthorized_error() -> None:
    """Test changePassword endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "tickets.change_password.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.tickets.change_password()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/tickets/password-change", None, 1)


def test_tickets_change_password_throws_forbidden_error() -> None:
    """Test changePassword endpoint error response (ForbiddenError) with WireMock"""
    test_id = "tickets.change_password.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.tickets.change_password()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/tickets/password-change", None, 1)


def test_tickets_change_password_throws_not_found_error() -> None:
    """Test changePassword endpoint error response (NotFoundError) with WireMock"""
    test_id = "tickets.change_password.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.tickets.change_password()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/tickets/password-change", None, 1)


def test_tickets_change_password_throws_too_many_requests_error() -> None:
    """Test changePassword endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "tickets.change_password.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.tickets.change_password()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/tickets/password-change", None, 1)
