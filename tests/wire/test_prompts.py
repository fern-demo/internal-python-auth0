import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_prompts_get_settings() -> None:
    """Test getSettings endpoint with WireMock"""
    test_id = "prompts.get_settings.0"
    client = get_client(test_id)
    client.prompts.get_settings()
    verify_request_count(test_id, "GET", "/prompts", None, 1)


def test_prompts_get_settings_throws_unauthorized_error() -> None:
    """Test getSettings endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "prompts.get_settings.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.prompts.get_settings()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts", None, 1)


def test_prompts_get_settings_throws_forbidden_error() -> None:
    """Test getSettings endpoint error response (ForbiddenError) with WireMock"""
    test_id = "prompts.get_settings.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.prompts.get_settings()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts", None, 1)


def test_prompts_get_settings_throws_too_many_requests_error() -> None:
    """Test getSettings endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "prompts.get_settings.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.prompts.get_settings()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts", None, 1)


def test_prompts_update_settings() -> None:
    """Test updateSettings endpoint with WireMock"""
    test_id = "prompts.update_settings.0"
    client = get_client(test_id)
    client.prompts.update_settings()
    verify_request_count(test_id, "PATCH", "/prompts", None, 1)


def test_prompts_update_settings_throws_bad_request_error() -> None:
    """Test updateSettings endpoint error response (BadRequestError) with WireMock"""
    test_id = "prompts.update_settings.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.prompts.update_settings()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/prompts", None, 1)


def test_prompts_update_settings_throws_unauthorized_error() -> None:
    """Test updateSettings endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "prompts.update_settings.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.prompts.update_settings()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/prompts", None, 1)


def test_prompts_update_settings_throws_forbidden_error() -> None:
    """Test updateSettings endpoint error response (ForbiddenError) with WireMock"""
    test_id = "prompts.update_settings.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.prompts.update_settings()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/prompts", None, 1)


def test_prompts_update_settings_throws_too_many_requests_error() -> None:
    """Test updateSettings endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "prompts.update_settings.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.prompts.update_settings()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/prompts", None, 1)
