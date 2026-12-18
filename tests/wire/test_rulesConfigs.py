import pytest
from .conftest import get_client, verify_request_count

from auth0.management import ForbiddenError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_rulesConfigs_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "rules_configs.list_.0"
    client = get_client(test_id)
    client.rules_configs.list()
    verify_request_count(test_id, "GET", "/rules-configs", None, 1)


def test_rulesConfigs_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "rules_configs.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.rules_configs.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/rules-configs", None, 1)


def test_rulesConfigs_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "rules_configs.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.rules_configs.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/rules-configs", None, 1)


def test_rulesConfigs_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "rules_configs.list_.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.rules_configs.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/rules-configs", None, 1)


def test_rulesConfigs_set_() -> None:
    """Test set endpoint with WireMock"""
    test_id = "rules_configs.set_.0"
    client = get_client(test_id)
    client.rules_configs.set(
        key="key",
        value="value",
    )
    verify_request_count(test_id, "PUT", "/rules-configs/key", None, 1)


def test_rulesConfigs_set__throws_unauthorized_error() -> None:
    """Test set endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "rules_configs.set_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.rules_configs.set(
            key="key",
            value="MY_RULES_CONFIG_VALUE",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/rules-configs/key", None, 1)


def test_rulesConfigs_set__throws_forbidden_error() -> None:
    """Test set endpoint error response (ForbiddenError) with WireMock"""
    test_id = "rules_configs.set_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.rules_configs.set(
            key="key",
            value="MY_RULES_CONFIG_VALUE",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/rules-configs/key", None, 1)


def test_rulesConfigs_set__throws_too_many_requests_error() -> None:
    """Test set endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "rules_configs.set_.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.rules_configs.set(
            key="key",
            value="MY_RULES_CONFIG_VALUE",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/rules-configs/key", None, 1)


def test_rulesConfigs_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "rules_configs.delete.0"
    client = get_client(test_id)
    client.rules_configs.delete(
        key="key",
    )
    verify_request_count(test_id, "DELETE", "/rules-configs/key", None, 1)


def test_rulesConfigs_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "rules_configs.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.rules_configs.delete(
            key="key",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/rules-configs/key", None, 1)


def test_rulesConfigs_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "rules_configs.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.rules_configs.delete(
            key="key",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/rules-configs/key", None, 1)


def test_rulesConfigs_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "rules_configs.delete.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.rules_configs.delete(
            key="key",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/rules-configs/key", None, 1)
