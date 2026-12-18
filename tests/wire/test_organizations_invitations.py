import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ForbiddenError,
    NotFoundError,
    OrganizationInvitationInvitee,
    OrganizationInvitationInviter,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_organizations_invitations_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "organizations.invitations.list_.0"
    client = get_client(test_id)
    client.organizations.invitations.list(
        id="id",
        page=1,
        per_page=1,
        include_totals=True,
        fields="fields",
        include_fields=True,
        sort="sort",
    )
    verify_request_count(
        test_id,
        "GET",
        "/organizations/id/invitations",
        {
            "page": "1",
            "per_page": "1",
            "include_totals": "true",
            "fields": "fields",
            "include_fields": "true",
            "sort": "sort",
        },
        1,
    )


def test_organizations_invitations_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.invitations.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.invitations.list(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/invitations", None, 1)


def test_organizations_invitations_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.invitations.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.invitations.list(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/invitations", None, 1)


def test_organizations_invitations_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.invitations.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.invitations.list(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/invitations", None, 1)


def test_organizations_invitations_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.invitations.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.invitations.list(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/invitations", None, 1)


def test_organizations_invitations_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.invitations.list_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.invitations.list(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/invitations", None, 1)


def test_organizations_invitations_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "organizations.invitations.create.0"
    client = get_client(test_id)
    client.organizations.invitations.create(
        id="id",
        inviter=OrganizationInvitationInviter(
            name="name",
        ),
        invitee=OrganizationInvitationInvitee(
            email="email",
        ),
        client_id="client_id",
    )
    verify_request_count(test_id, "POST", "/organizations/id/invitations", None, 1)


def test_organizations_invitations_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.invitations.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.invitations.create(
            id="id",
            inviter=OrganizationInvitationInviter(
                name="Jane Doe",
            ),
            invitee=OrganizationInvitationInvitee(
                email="john.doe@gmail.com",
            ),
            client_id="AaiyAPdpYdesoKnqjj8HJqRn4T5titww",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/invitations", None, 1)


def test_organizations_invitations_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.invitations.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.invitations.create(
            id="id",
            inviter=OrganizationInvitationInviter(
                name="Jane Doe",
            ),
            invitee=OrganizationInvitationInvitee(
                email="john.doe@gmail.com",
            ),
            client_id="AaiyAPdpYdesoKnqjj8HJqRn4T5titww",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/invitations", None, 1)


def test_organizations_invitations_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.invitations.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.invitations.create(
            id="id",
            inviter=OrganizationInvitationInviter(
                name="Jane Doe",
            ),
            invitee=OrganizationInvitationInvitee(
                email="john.doe@gmail.com",
            ),
            client_id="AaiyAPdpYdesoKnqjj8HJqRn4T5titww",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/invitations", None, 1)


def test_organizations_invitations_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.invitations.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.invitations.create(
            id="id",
            inviter=OrganizationInvitationInviter(
                name="Jane Doe",
            ),
            invitee=OrganizationInvitationInvitee(
                email="john.doe@gmail.com",
            ),
            client_id="AaiyAPdpYdesoKnqjj8HJqRn4T5titww",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/invitations", None, 1)


def test_organizations_invitations_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.invitations.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.invitations.create(
            id="id",
            inviter=OrganizationInvitationInviter(
                name="Jane Doe",
            ),
            invitee=OrganizationInvitationInvitee(
                email="john.doe@gmail.com",
            ),
            client_id="AaiyAPdpYdesoKnqjj8HJqRn4T5titww",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/organizations/id/invitations", None, 1)


def test_organizations_invitations_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "organizations.invitations.get.0"
    client = get_client(test_id)
    client.organizations.invitations.get(
        id="id",
        invitation_id="invitation_id",
        fields="fields",
        include_fields=True,
    )
    verify_request_count(
        test_id, "GET", "/organizations/id/invitations/invitation_id", {"fields": "fields", "include_fields": "true"}, 1
    )


def test_organizations_invitations_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "organizations.invitations.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.organizations.invitations.get(
            id="id",
            invitation_id="invitation_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/invitations/invitation_id", None, 1)


def test_organizations_invitations_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.invitations.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.invitations.get(
            id="id",
            invitation_id="invitation_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/invitations/invitation_id", None, 1)


def test_organizations_invitations_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.invitations.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.invitations.get(
            id="id",
            invitation_id="invitation_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/invitations/invitation_id", None, 1)


def test_organizations_invitations_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.invitations.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.invitations.get(
            id="id",
            invitation_id="invitation_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/invitations/invitation_id", None, 1)


def test_organizations_invitations_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.invitations.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.invitations.get(
            id="id",
            invitation_id="invitation_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/organizations/id/invitations/invitation_id", None, 1)


def test_organizations_invitations_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "organizations.invitations.delete.0"
    client = get_client(test_id)
    client.organizations.invitations.delete(
        id="id",
        invitation_id="invitation_id",
    )
    verify_request_count(test_id, "DELETE", "/organizations/id/invitations/invitation_id", None, 1)


def test_organizations_invitations_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "organizations.invitations.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.organizations.invitations.delete(
            id="id",
            invitation_id="invitation_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/invitations/invitation_id", None, 1)


def test_organizations_invitations_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "organizations.invitations.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.organizations.invitations.delete(
            id="id",
            invitation_id="invitation_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/invitations/invitation_id", None, 1)


def test_organizations_invitations_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "organizations.invitations.delete.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.organizations.invitations.delete(
            id="id",
            invitation_id="invitation_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/invitations/invitation_id", None, 1)


def test_organizations_invitations_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "organizations.invitations.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.organizations.invitations.delete(
            id="id",
            invitation_id="invitation_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/organizations/id/invitations/invitation_id", None, 1)
