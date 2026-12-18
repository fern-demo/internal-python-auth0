import pytest
from .conftest import get_client, verify_request_count

from auth0.management import ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_supplementalSignals_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "supplemental_signals.get.0"
    client = get_client(test_id)
    client.supplemental_signals.get()
    verify_request_count(test_id, "GET", "/supplemental-signals", None, 1)


def test_supplementalSignals_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "supplemental_signals.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.supplemental_signals.get()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/supplemental-signals", None, 1)


def test_supplementalSignals_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "supplemental_signals.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.supplemental_signals.get()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/supplemental-signals", None, 1)


def test_supplementalSignals_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "supplemental_signals.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.supplemental_signals.get()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/supplemental-signals", None, 1)


def test_supplementalSignals_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "supplemental_signals.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.supplemental_signals.get()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/supplemental-signals", None, 1)


def test_supplementalSignals_patch() -> None:
    """Test patch endpoint with WireMock"""
    test_id = "supplemental_signals.patch.0"
    client = get_client(test_id)
    client.supplemental_signals.patch(
        akamai_enabled=True,
    )
    verify_request_count(test_id, "PATCH", "/supplemental-signals", None, 1)


def test_supplementalSignals_patch_throws_unauthorized_error() -> None:
    """Test patch endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "supplemental_signals.patch.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.supplemental_signals.patch(
            akamai_enabled=True,
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/supplemental-signals", None, 1)


def test_supplementalSignals_patch_throws_forbidden_error() -> None:
    """Test patch endpoint error response (ForbiddenError) with WireMock"""
    test_id = "supplemental_signals.patch.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.supplemental_signals.patch(
            akamai_enabled=True,
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/supplemental-signals", None, 1)


def test_supplementalSignals_patch_throws_not_found_error() -> None:
    """Test patch endpoint error response (NotFoundError) with WireMock"""
    test_id = "supplemental_signals.patch.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.supplemental_signals.patch(
            akamai_enabled=True,
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/supplemental-signals", None, 1)


def test_supplementalSignals_patch_throws_too_many_requests_error() -> None:
    """Test patch endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "supplemental_signals.patch.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.supplemental_signals.patch(
            akamai_enabled=True,
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/supplemental-signals", None, 1)
