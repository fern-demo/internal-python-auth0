import pytest
from .conftest import get_client, verify_request_count

from auth0.management import ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_attackProtection_phoneProviderProtection_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "attack_protection.phone_provider_protection.get.0"
    client = get_client(test_id)
    client.attack_protection.phone_provider_protection.get()
    verify_request_count(test_id, "GET", "/attack-protection/phone-provider-protection", None, 1)


def test_attackProtection_phoneProviderProtection_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "attack_protection.phone_provider_protection.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.attack_protection.phone_provider_protection.get()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/attack-protection/phone-provider-protection", None, 1)


def test_attackProtection_phoneProviderProtection_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "attack_protection.phone_provider_protection.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.attack_protection.phone_provider_protection.get()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/attack-protection/phone-provider-protection", None, 1)


def test_attackProtection_phoneProviderProtection_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "attack_protection.phone_provider_protection.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.attack_protection.phone_provider_protection.get()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/attack-protection/phone-provider-protection", None, 1)


def test_attackProtection_phoneProviderProtection_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "attack_protection.phone_provider_protection.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.attack_protection.phone_provider_protection.get()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/attack-protection/phone-provider-protection", None, 1)


def test_attackProtection_phoneProviderProtection_patch() -> None:
    """Test patch endpoint with WireMock"""
    test_id = "attack_protection.phone_provider_protection.patch.0"
    client = get_client(test_id)
    client.attack_protection.phone_provider_protection.patch(
        type="exponential",
    )
    verify_request_count(test_id, "PATCH", "/attack-protection/phone-provider-protection", None, 1)


def test_attackProtection_phoneProviderProtection_patch_throws_unauthorized_error() -> None:
    """Test patch endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "attack_protection.phone_provider_protection.patch.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.attack_protection.phone_provider_protection.patch(
            type="exponential",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/attack-protection/phone-provider-protection", None, 1)


def test_attackProtection_phoneProviderProtection_patch_throws_forbidden_error() -> None:
    """Test patch endpoint error response (ForbiddenError) with WireMock"""
    test_id = "attack_protection.phone_provider_protection.patch.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.attack_protection.phone_provider_protection.patch(
            type="exponential",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/attack-protection/phone-provider-protection", None, 1)


def test_attackProtection_phoneProviderProtection_patch_throws_too_many_requests_error() -> None:
    """Test patch endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "attack_protection.phone_provider_protection.patch.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.attack_protection.phone_provider_protection.patch(
            type="exponential",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/attack-protection/phone-provider-protection", None, 1)
