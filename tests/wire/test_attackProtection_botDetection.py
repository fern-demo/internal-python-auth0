import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_attackProtection_botDetection_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "attack_protection.bot_detection.get.0"
    client = get_client(test_id)
    client.attack_protection.bot_detection.get()
    verify_request_count(test_id, "GET", "/attack-protection/bot-detection", None, 1)


def test_attackProtection_botDetection_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "attack_protection.bot_detection.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.attack_protection.bot_detection.get()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/attack-protection/bot-detection", None, 1)


def test_attackProtection_botDetection_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "attack_protection.bot_detection.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.attack_protection.bot_detection.get()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/attack-protection/bot-detection", None, 1)


def test_attackProtection_botDetection_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "attack_protection.bot_detection.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.attack_protection.bot_detection.get()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/attack-protection/bot-detection", None, 1)


def test_attackProtection_botDetection_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "attack_protection.bot_detection.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.attack_protection.bot_detection.get()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/attack-protection/bot-detection", None, 1)


def test_attackProtection_botDetection_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "attack_protection.bot_detection.update.0"
    client = get_client(test_id)
    client.attack_protection.bot_detection.update()
    verify_request_count(test_id, "PATCH", "/attack-protection/bot-detection", None, 1)


def test_attackProtection_botDetection_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "attack_protection.bot_detection.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.attack_protection.bot_detection.update()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/attack-protection/bot-detection", None, 1)


def test_attackProtection_botDetection_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "attack_protection.bot_detection.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.attack_protection.bot_detection.update()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/attack-protection/bot-detection", None, 1)


def test_attackProtection_botDetection_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "attack_protection.bot_detection.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.attack_protection.bot_detection.update()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/attack-protection/bot-detection", None, 1)


def test_attackProtection_botDetection_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "attack_protection.bot_detection.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.attack_protection.bot_detection.update()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/attack-protection/bot-detection", None, 1)


def test_attackProtection_botDetection_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "attack_protection.bot_detection.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.attack_protection.bot_detection.update()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/attack-protection/bot-detection", None, 1)
