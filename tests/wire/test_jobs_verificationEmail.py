import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_jobs_verificationEmail_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "jobs.verification_email.create.0"
    client = get_client(test_id)
    client.jobs.verification_email.create(
        user_id="user_id",
    )
    verify_request_count(test_id, "POST", "/jobs/verification-email", None, 1)


def test_jobs_verificationEmail_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "jobs.verification_email.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.jobs.verification_email.create(
            user_id="google-oauth2|1234",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/jobs/verification-email", None, 1)


def test_jobs_verificationEmail_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "jobs.verification_email.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.jobs.verification_email.create(
            user_id="google-oauth2|1234",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/jobs/verification-email", None, 1)


def test_jobs_verificationEmail_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "jobs.verification_email.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.jobs.verification_email.create(
            user_id="google-oauth2|1234",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/jobs/verification-email", None, 1)


def test_jobs_verificationEmail_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "jobs.verification_email.create.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.jobs.verification_email.create(
            user_id="google-oauth2|1234",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/jobs/verification-email", None, 1)
