import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_guardian_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "guardian.get.0"
    client = get_client(test_id)
    client.guardian.get()
    verify_request_count(test_id, "GET", "/guardian/settings", None, 1)


def test_guardian_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.get()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/settings", None, 1)


def test_guardian_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.get()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/settings", None, 1)


def test_guardian_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "guardian.get.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.guardian.get()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/settings", None, 1)


def test_guardian_set_() -> None:
    """Test set endpoint with WireMock"""
    test_id = "guardian.set_.0"
    client = get_client(test_id)
    client.guardian.set(
        display_remember_me_checkbox=True,
        remember_me_default_value=True,
        mfa_session_inactivity_timeout=1,
        mfa_session_overall_timeout=1,
    )
    verify_request_count(test_id, "PUT", "/guardian/settings", None, 1)


def test_guardian_set__throws_bad_request_error() -> None:
    """Test set endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.set_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.set(
            display_remember_me_checkbox=True,
            remember_me_default_value=True,
            mfa_session_inactivity_timeout=2592000,
            mfa_session_overall_timeout=7776000,
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/settings", None, 1)


def test_guardian_set__throws_unauthorized_error() -> None:
    """Test set endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.set_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.set(
            display_remember_me_checkbox=True,
            remember_me_default_value=True,
            mfa_session_inactivity_timeout=2592000,
            mfa_session_overall_timeout=7776000,
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/settings", None, 1)


def test_guardian_set__throws_forbidden_error() -> None:
    """Test set endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.set_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.set(
            display_remember_me_checkbox=True,
            remember_me_default_value=True,
            mfa_session_inactivity_timeout=2592000,
            mfa_session_overall_timeout=7776000,
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/settings", None, 1)


def test_guardian_set__throws_too_many_requests_error() -> None:
    """Test set endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "guardian.set_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.guardian.set(
            display_remember_me_checkbox=True,
            remember_me_default_value=True,
            mfa_session_inactivity_timeout=2592000,
            mfa_session_overall_timeout=7776000,
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/settings", None, 1)
