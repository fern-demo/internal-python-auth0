import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_users_multifactor_invalidate_remember_browser() -> None:
    """Test invalidateRememberBrowser endpoint with WireMock"""
    test_id = "users.multifactor.invalidate_remember_browser.0"
    client = get_client(test_id)
    client.users.multifactor.invalidate_remember_browser(
        id="id",
    )
    verify_request_count(test_id, "POST", "/users/id/multifactor/actions/invalidate-remember-browser", None, 1)


def test_users_multifactor_invalidate_remember_browser_throws_bad_request_error() -> None:
    """Test invalidateRememberBrowser endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.multifactor.invalidate_remember_browser.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.multifactor.invalidate_remember_browser(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/multifactor/actions/invalidate-remember-browser", None, 1)


def test_users_multifactor_invalidate_remember_browser_throws_unauthorized_error() -> None:
    """Test invalidateRememberBrowser endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.multifactor.invalidate_remember_browser.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.multifactor.invalidate_remember_browser(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/multifactor/actions/invalidate-remember-browser", None, 1)


def test_users_multifactor_invalidate_remember_browser_throws_forbidden_error() -> None:
    """Test invalidateRememberBrowser endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.multifactor.invalidate_remember_browser.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.multifactor.invalidate_remember_browser(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/multifactor/actions/invalidate-remember-browser", None, 1)


def test_users_multifactor_delete_provider() -> None:
    """Test deleteProvider endpoint with WireMock"""
    test_id = "users.multifactor.delete_provider.0"
    client = get_client(test_id)
    client.users.multifactor.delete_provider(
        id="id",
        provider="duo",
    )
    verify_request_count(test_id, "DELETE", "/users/id/multifactor/duo", None, 1)


def test_users_multifactor_delete_provider_throws_bad_request_error() -> None:
    """Test deleteProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.multifactor.delete_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.multifactor.delete_provider(
            id="id",
            provider="duo",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/multifactor/duo", None, 1)


def test_users_multifactor_delete_provider_throws_unauthorized_error() -> None:
    """Test deleteProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.multifactor.delete_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.multifactor.delete_provider(
            id="id",
            provider="duo",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/multifactor/duo", None, 1)


def test_users_multifactor_delete_provider_throws_forbidden_error() -> None:
    """Test deleteProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.multifactor.delete_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.multifactor.delete_provider(
            id="id",
            provider="duo",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/multifactor/duo", None, 1)


def test_users_multifactor_delete_provider_throws_not_found_error() -> None:
    """Test deleteProvider endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.multifactor.delete_provider.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.multifactor.delete_provider(
            id="id",
            provider="duo",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/multifactor/duo", None, 1)


def test_users_multifactor_delete_provider_throws_too_many_requests_error() -> None:
    """Test deleteProvider endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.multifactor.delete_provider.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.multifactor.delete_provider(
            id="id",
            provider="duo",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/multifactor/duo", None, 1)
