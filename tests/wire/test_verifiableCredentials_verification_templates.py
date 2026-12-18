import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    MdlPresentationProperties,
    MdlPresentationRequest,
    MdlPresentationRequestProperties,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_verifiableCredentials_verification_templates_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "verifiable_credentials.verification.templates.list_.0"
    client = get_client(test_id)
    client.verifiable_credentials.verification.templates.list(
        from_="from",
        take=1,
    )
    verify_request_count(
        test_id, "GET", "/verifiable-credentials/verification/templates", {"from": "from", "take": "1"}, 1
    )


def test_verifiableCredentials_verification_templates_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.verifiable_credentials.verification.templates.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/verifiable-credentials/verification/templates", None, 1)


def test_verifiableCredentials_verification_templates_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.verifiable_credentials.verification.templates.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/verifiable-credentials/verification/templates", None, 1)


def test_verifiableCredentials_verification_templates_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.verifiable_credentials.verification.templates.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/verifiable-credentials/verification/templates", None, 1)


def test_verifiableCredentials_verification_templates_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.verifiable_credentials.verification.templates.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/verifiable-credentials/verification/templates", None, 1)


def test_verifiableCredentials_verification_templates_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "verifiable_credentials.verification.templates.create.0"
    client = get_client(test_id)
    client.verifiable_credentials.verification.templates.create(
        name="name",
        type="type",
        dialect="dialect",
        presentation=MdlPresentationRequest(
            org_iso_18013_5_1_m_dl=MdlPresentationRequestProperties(
                org_iso_18013_5_1=MdlPresentationProperties(),
            ),
        ),
        well_known_trusted_issuers="well_known_trusted_issuers",
    )
    verify_request_count(test_id, "POST", "/verifiable-credentials/verification/templates", None, 1)


def test_verifiableCredentials_verification_templates_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.verifiable_credentials.verification.templates.create(
            name="x",
            type="x",
            dialect="dialect",
            presentation=MdlPresentationRequest(
                org_iso_18013_5_1_m_dl=MdlPresentationRequestProperties(
                    org_iso_18013_5_1=MdlPresentationProperties(),
                ),
            ),
            well_known_trusted_issuers="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/verifiable-credentials/verification/templates", None, 1)


def test_verifiableCredentials_verification_templates_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.verifiable_credentials.verification.templates.create(
            name="x",
            type="x",
            dialect="dialect",
            presentation=MdlPresentationRequest(
                org_iso_18013_5_1_m_dl=MdlPresentationRequestProperties(
                    org_iso_18013_5_1=MdlPresentationProperties(),
                ),
            ),
            well_known_trusted_issuers="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/verifiable-credentials/verification/templates", None, 1)


def test_verifiableCredentials_verification_templates_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.verifiable_credentials.verification.templates.create(
            name="x",
            type="x",
            dialect="dialect",
            presentation=MdlPresentationRequest(
                org_iso_18013_5_1_m_dl=MdlPresentationRequestProperties(
                    org_iso_18013_5_1=MdlPresentationProperties(),
                ),
            ),
            well_known_trusted_issuers="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/verifiable-credentials/verification/templates", None, 1)


def test_verifiableCredentials_verification_templates_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.verifiable_credentials.verification.templates.create(
            name="x",
            type="x",
            dialect="dialect",
            presentation=MdlPresentationRequest(
                org_iso_18013_5_1_m_dl=MdlPresentationRequestProperties(
                    org_iso_18013_5_1=MdlPresentationProperties(),
                ),
            ),
            well_known_trusted_issuers="x",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/verifiable-credentials/verification/templates", None, 1)


def test_verifiableCredentials_verification_templates_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.verifiable_credentials.verification.templates.create(
            name="x",
            type="x",
            dialect="dialect",
            presentation=MdlPresentationRequest(
                org_iso_18013_5_1_m_dl=MdlPresentationRequestProperties(
                    org_iso_18013_5_1=MdlPresentationProperties(),
                ),
            ),
            well_known_trusted_issuers="x",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/verifiable-credentials/verification/templates", None, 1)


def test_verifiableCredentials_verification_templates_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "verifiable_credentials.verification.templates.get.0"
    client = get_client(test_id)
    client.verifiable_credentials.verification.templates.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/verifiable-credentials/verification/templates/id", None, 1)


def test_verifiableCredentials_verification_templates_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.verifiable_credentials.verification.templates.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/verifiable-credentials/verification/templates/id", None, 1)


def test_verifiableCredentials_verification_templates_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.verifiable_credentials.verification.templates.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/verifiable-credentials/verification/templates/id", None, 1)


def test_verifiableCredentials_verification_templates_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.verifiable_credentials.verification.templates.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/verifiable-credentials/verification/templates/id", None, 1)


def test_verifiableCredentials_verification_templates_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.verifiable_credentials.verification.templates.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/verifiable-credentials/verification/templates/id", None, 1)


def test_verifiableCredentials_verification_templates_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.verifiable_credentials.verification.templates.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/verifiable-credentials/verification/templates/id", None, 1)


def test_verifiableCredentials_verification_templates_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "verifiable_credentials.verification.templates.delete.0"
    client = get_client(test_id)
    client.verifiable_credentials.verification.templates.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/verifiable-credentials/verification/templates/id", None, 1)


def test_verifiableCredentials_verification_templates_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.verifiable_credentials.verification.templates.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/verifiable-credentials/verification/templates/id", None, 1)


def test_verifiableCredentials_verification_templates_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.verifiable_credentials.verification.templates.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/verifiable-credentials/verification/templates/id", None, 1)


def test_verifiableCredentials_verification_templates_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.verifiable_credentials.verification.templates.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/verifiable-credentials/verification/templates/id", None, 1)


def test_verifiableCredentials_verification_templates_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.verifiable_credentials.verification.templates.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/verifiable-credentials/verification/templates/id", None, 1)


def test_verifiableCredentials_verification_templates_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "verifiable_credentials.verification.templates.update.0"
    client = get_client(test_id)
    client.verifiable_credentials.verification.templates.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/verifiable-credentials/verification/templates/id", None, 1)


def test_verifiableCredentials_verification_templates_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.verifiable_credentials.verification.templates.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/verifiable-credentials/verification/templates/id", None, 1)


def test_verifiableCredentials_verification_templates_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.verifiable_credentials.verification.templates.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/verifiable-credentials/verification/templates/id", None, 1)


def test_verifiableCredentials_verification_templates_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.verifiable_credentials.verification.templates.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/verifiable-credentials/verification/templates/id", None, 1)


def test_verifiableCredentials_verification_templates_update_throws_conflict_error() -> None:
    """Test update endpoint error response (ConflictError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.update.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.verifiable_credentials.verification.templates.update(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/verifiable-credentials/verification/templates/id", None, 1)


def test_verifiableCredentials_verification_templates_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "verifiable_credentials.verification.templates.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.verifiable_credentials.verification.templates.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/verifiable-credentials/verification/templates/id", None, 1)
