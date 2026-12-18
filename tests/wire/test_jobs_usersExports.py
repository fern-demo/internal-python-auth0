import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_jobs_usersExports_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "jobs.users_exports.create.0"
    client = get_client(test_id)
    client.jobs.users_exports.create()
    verify_request_count(test_id, "POST", "/jobs/users-exports", None, 1)


def test_jobs_usersExports_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "jobs.users_exports.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.jobs.users_exports.create()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/jobs/users-exports", None, 1)


def test_jobs_usersExports_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "jobs.users_exports.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.jobs.users_exports.create()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/jobs/users-exports", None, 1)


def test_jobs_usersExports_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "jobs.users_exports.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.jobs.users_exports.create()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/jobs/users-exports", None, 1)


def test_jobs_usersExports_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "jobs.users_exports.create.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.jobs.users_exports.create()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/jobs/users-exports", None, 1)
