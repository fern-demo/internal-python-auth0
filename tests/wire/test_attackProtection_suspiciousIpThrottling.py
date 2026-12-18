import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_attackProtection_suspiciousIpThrottling_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "attack_protection.suspicious_ip_throttling.get.0"
    client = get_client(test_id)
    client.attack_protection.suspicious_ip_throttling.get()
    verify_request_count(test_id, "GET", "/attack-protection/suspicious-ip-throttling", None, 1)


def test_attackProtection_suspiciousIpThrottling_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "attack_protection.suspicious_ip_throttling.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.attack_protection.suspicious_ip_throttling.get()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/attack-protection/suspicious-ip-throttling", None, 1)


def test_attackProtection_suspiciousIpThrottling_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "attack_protection.suspicious_ip_throttling.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.attack_protection.suspicious_ip_throttling.get()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/attack-protection/suspicious-ip-throttling", None, 1)


def test_attackProtection_suspiciousIpThrottling_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "attack_protection.suspicious_ip_throttling.get.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.attack_protection.suspicious_ip_throttling.get()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/attack-protection/suspicious-ip-throttling", None, 1)


def test_attackProtection_suspiciousIpThrottling_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "attack_protection.suspicious_ip_throttling.update.0"
    client = get_client(test_id)
    client.attack_protection.suspicious_ip_throttling.update()
    verify_request_count(test_id, "PATCH", "/attack-protection/suspicious-ip-throttling", None, 1)


def test_attackProtection_suspiciousIpThrottling_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "attack_protection.suspicious_ip_throttling.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.attack_protection.suspicious_ip_throttling.update()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/attack-protection/suspicious-ip-throttling", None, 1)


def test_attackProtection_suspiciousIpThrottling_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "attack_protection.suspicious_ip_throttling.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.attack_protection.suspicious_ip_throttling.update()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/attack-protection/suspicious-ip-throttling", None, 1)


def test_attackProtection_suspiciousIpThrottling_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "attack_protection.suspicious_ip_throttling.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.attack_protection.suspicious_ip_throttling.update()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/attack-protection/suspicious-ip-throttling", None, 1)


def test_attackProtection_suspiciousIpThrottling_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "attack_protection.suspicious_ip_throttling.update.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.attack_protection.suspicious_ip_throttling.update()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/attack-protection/suspicious-ip-throttling", None, 1)
