import pytest
from .conftest import get_client, verify_request_count

from auth0.management import ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_selfServiceProfiles_customText_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "self_service_profiles.custom_text.list_.0"
    client = get_client(test_id)
    client.self_service_profiles.custom_text.list(
        id="id",
        language="en",
        page="get-started",
    )
    verify_request_count(test_id, "GET", "/self-service-profiles/id/custom-text/en/get-started", None, 1)


def test_selfServiceProfiles_customText_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "self_service_profiles.custom_text.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.self_service_profiles.custom_text.list(
            id="id",
            language="en",
            page="get-started",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/self-service-profiles/id/custom-text/en/get-started", None, 1)


def test_selfServiceProfiles_customText_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "self_service_profiles.custom_text.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.self_service_profiles.custom_text.list(
            id="id",
            language="en",
            page="get-started",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/self-service-profiles/id/custom-text/en/get-started", None, 1)


def test_selfServiceProfiles_customText_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "self_service_profiles.custom_text.list_.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.self_service_profiles.custom_text.list(
            id="id",
            language="en",
            page="get-started",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/self-service-profiles/id/custom-text/en/get-started", None, 1)


def test_selfServiceProfiles_customText_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "self_service_profiles.custom_text.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.self_service_profiles.custom_text.list(
            id="id",
            language="en",
            page="get-started",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/self-service-profiles/id/custom-text/en/get-started", None, 1)


def test_selfServiceProfiles_customText_set_() -> None:
    """Test set endpoint with WireMock"""
    test_id = "self_service_profiles.custom_text.set_.0"
    client = get_client(test_id)
    client.self_service_profiles.custom_text.set(
        id="id",
        language="en",
        page="get-started",
        request={"key": "value"},
    )
    verify_request_count(test_id, "PUT", "/self-service-profiles/id/custom-text/en/get-started", None, 1)


def test_selfServiceProfiles_customText_set__throws_unauthorized_error() -> None:
    """Test set endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "self_service_profiles.custom_text.set_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.self_service_profiles.custom_text.set(
            id="id",
            language="en",
            page="get-started",
            request={"string": "string"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/self-service-profiles/id/custom-text/en/get-started", None, 1)


def test_selfServiceProfiles_customText_set__throws_forbidden_error() -> None:
    """Test set endpoint error response (ForbiddenError) with WireMock"""
    test_id = "self_service_profiles.custom_text.set_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.self_service_profiles.custom_text.set(
            id="id",
            language="en",
            page="get-started",
            request={"string": "string"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/self-service-profiles/id/custom-text/en/get-started", None, 1)


def test_selfServiceProfiles_customText_set__throws_not_found_error() -> None:
    """Test set endpoint error response (NotFoundError) with WireMock"""
    test_id = "self_service_profiles.custom_text.set_.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.self_service_profiles.custom_text.set(
            id="id",
            language="en",
            page="get-started",
            request={"string": "string"},
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/self-service-profiles/id/custom-text/en/get-started", None, 1)


def test_selfServiceProfiles_customText_set__throws_too_many_requests_error() -> None:
    """Test set endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "self_service_profiles.custom_text.set_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.self_service_profiles.custom_text.set(
            id="id",
            language="en",
            page="get-started",
            request={"string": "string"},
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/self-service-profiles/id/custom-text/en/get-started", None, 1)
