import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_riskAssessments_settings_newDevice_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "risk_assessments.settings.new_device.get.0"
    client = get_client(test_id)
    client.risk_assessments.settings.new_device.get()
    verify_request_count(test_id, "GET", "/risk-assessments/settings/new-device", None, 1)


def test_riskAssessments_settings_newDevice_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "risk_assessments.settings.new_device.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.risk_assessments.settings.new_device.get()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/risk-assessments/settings/new-device", None, 1)


def test_riskAssessments_settings_newDevice_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "risk_assessments.settings.new_device.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.risk_assessments.settings.new_device.get()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/risk-assessments/settings/new-device", None, 1)


def test_riskAssessments_settings_newDevice_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "risk_assessments.settings.new_device.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.risk_assessments.settings.new_device.get()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/risk-assessments/settings/new-device", None, 1)


def test_riskAssessments_settings_newDevice_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "risk_assessments.settings.new_device.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.risk_assessments.settings.new_device.get()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/risk-assessments/settings/new-device", None, 1)


def test_riskAssessments_settings_newDevice_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "risk_assessments.settings.new_device.update.0"
    client = get_client(test_id)
    client.risk_assessments.settings.new_device.update(
        remember_for=1,
    )
    verify_request_count(test_id, "PATCH", "/risk-assessments/settings/new-device", None, 1)


def test_riskAssessments_settings_newDevice_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "risk_assessments.settings.new_device.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.risk_assessments.settings.new_device.update(
            remember_for=365,
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/risk-assessments/settings/new-device", None, 1)


def test_riskAssessments_settings_newDevice_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "risk_assessments.settings.new_device.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.risk_assessments.settings.new_device.update(
            remember_for=365,
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/risk-assessments/settings/new-device", None, 1)


def test_riskAssessments_settings_newDevice_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "risk_assessments.settings.new_device.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.risk_assessments.settings.new_device.update(
            remember_for=365,
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/risk-assessments/settings/new-device", None, 1)


def test_riskAssessments_settings_newDevice_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "risk_assessments.settings.new_device.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.risk_assessments.settings.new_device.update(
            remember_for=365,
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/risk-assessments/settings/new-device", None, 1)


def test_riskAssessments_settings_newDevice_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "risk_assessments.settings.new_device.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.risk_assessments.settings.new_device.update(
            remember_for=365,
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/risk-assessments/settings/new-device", None, 1)
