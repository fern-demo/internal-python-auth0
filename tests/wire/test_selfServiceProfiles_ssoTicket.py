import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ConflictError, ForbiddenError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_selfServiceProfiles_ssoTicket_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "self_service_profiles.sso_ticket.create.0"
    client = get_client(test_id)
    client.self_service_profiles.sso_ticket.create(
        id="id",
    )
    verify_request_count(test_id, "POST", "/self-service-profiles/id/sso-ticket", None, 1)


def test_selfServiceProfiles_ssoTicket_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "self_service_profiles.sso_ticket.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.self_service_profiles.sso_ticket.create(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/self-service-profiles/id/sso-ticket", None, 1)


def test_selfServiceProfiles_ssoTicket_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "self_service_profiles.sso_ticket.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.self_service_profiles.sso_ticket.create(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/self-service-profiles/id/sso-ticket", None, 1)


def test_selfServiceProfiles_ssoTicket_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "self_service_profiles.sso_ticket.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.self_service_profiles.sso_ticket.create(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/self-service-profiles/id/sso-ticket", None, 1)


def test_selfServiceProfiles_ssoTicket_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "self_service_profiles.sso_ticket.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.self_service_profiles.sso_ticket.create(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/self-service-profiles/id/sso-ticket", None, 1)


def test_selfServiceProfiles_ssoTicket_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "self_service_profiles.sso_ticket.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.self_service_profiles.sso_ticket.create(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/self-service-profiles/id/sso-ticket", None, 1)


def test_selfServiceProfiles_ssoTicket_revoke() -> None:
    """Test revoke endpoint with WireMock"""
    test_id = "self_service_profiles.sso_ticket.revoke.0"
    client = get_client(test_id)
    client.self_service_profiles.sso_ticket.revoke(
        profile_id="profileId",
        id="id",
    )
    verify_request_count(test_id, "POST", "/self-service-profiles/profileId/sso-ticket/id/revoke", None, 1)


def test_selfServiceProfiles_ssoTicket_revoke_throws_unauthorized_error() -> None:
    """Test revoke endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "self_service_profiles.sso_ticket.revoke.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.self_service_profiles.sso_ticket.revoke(
            profile_id="profileId",
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/self-service-profiles/profileId/sso-ticket/id/revoke", None, 1)


def test_selfServiceProfiles_ssoTicket_revoke_throws_forbidden_error() -> None:
    """Test revoke endpoint error response (ForbiddenError) with WireMock"""
    test_id = "self_service_profiles.sso_ticket.revoke.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.self_service_profiles.sso_ticket.revoke(
            profile_id="profileId",
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/self-service-profiles/profileId/sso-ticket/id/revoke", None, 1)


def test_selfServiceProfiles_ssoTicket_revoke_throws_too_many_requests_error() -> None:
    """Test revoke endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "self_service_profiles.sso_ticket.revoke.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.self_service_profiles.sso_ticket.revoke(
            profile_id="profileId",
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/self-service-profiles/profileId/sso-ticket/id/revoke", None, 1)
