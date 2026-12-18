import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_guardian_factors_duo_settings_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "guardian.factors.duo.settings.get.0"
    client = get_client(test_id)
    client.guardian.factors.duo.settings.get()
    verify_request_count(test_id, "GET", "/guardian/factors/duo/settings", None, 1)


def test_guardian_factors_duo_settings_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.duo.settings.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.duo.settings.get()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/duo/settings", None, 1)


def test_guardian_factors_duo_settings_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.duo.settings.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.duo.settings.get()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/duo/settings", None, 1)


def test_guardian_factors_duo_settings_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.duo.settings.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.duo.settings.get()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/duo/settings", None, 1)


def test_guardian_factors_duo_settings_set_() -> None:
    """Test set endpoint with WireMock"""
    test_id = "guardian.factors.duo.settings.set_.0"
    client = get_client(test_id)
    client.guardian.factors.duo.settings.set()
    verify_request_count(test_id, "PUT", "/guardian/factors/duo/settings", None, 1)


def test_guardian_factors_duo_settings_set__throws_bad_request_error() -> None:
    """Test set endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.duo.settings.set_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.duo.settings.set()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/duo/settings", None, 1)


def test_guardian_factors_duo_settings_set__throws_unauthorized_error() -> None:
    """Test set endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.duo.settings.set_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.duo.settings.set()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/duo/settings", None, 1)


def test_guardian_factors_duo_settings_set__throws_forbidden_error() -> None:
    """Test set endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.duo.settings.set_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.duo.settings.set()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/duo/settings", None, 1)


def test_guardian_factors_duo_settings_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "guardian.factors.duo.settings.update.0"
    client = get_client(test_id)
    client.guardian.factors.duo.settings.update()
    verify_request_count(test_id, "PATCH", "/guardian/factors/duo/settings", None, 1)


def test_guardian_factors_duo_settings_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.duo.settings.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.duo.settings.update()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/guardian/factors/duo/settings", None, 1)


def test_guardian_factors_duo_settings_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.duo.settings.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.duo.settings.update()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/guardian/factors/duo/settings", None, 1)


def test_guardian_factors_duo_settings_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.duo.settings.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.duo.settings.update()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/guardian/factors/duo/settings", None, 1)
