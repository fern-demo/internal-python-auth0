import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    ServiceUnavailableError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_users_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "users.list_.0"
    client = get_client(test_id)
    client.users.list(
        page=1,
        per_page=1,
        include_totals=True,
        sort="sort",
        connection="connection",
        fields="fields",
        include_fields=True,
        q="q",
        search_engine="v1",
        primary_order=True,
    )
    verify_request_count(
        test_id,
        "GET",
        "/users",
        {
            "page": "1",
            "per_page": "1",
            "include_totals": "true",
            "sort": "sort",
            "connection": "connection",
            "fields": "fields",
            "include_fields": "true",
            "q": "q",
            "search_engine": "v1",
            "primary_order": "true",
        },
        1,
    )


def test_users_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users", None, 1)


def test_users_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users", None, 1)


def test_users_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users", None, 1)


def test_users_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users", None, 1)


def test_users_list__throws_service_unavailable_error() -> None:
    """Test list endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "users.list_.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.users.list()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users", None, 1)


def test_users_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "users.create.0"
    client = get_client(test_id)
    client.users.create(
        connection="connection",
    )
    verify_request_count(test_id, "POST", "/users", None, 1)


def test_users_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.create(
            connection="Initial-Connection",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users", None, 1)


def test_users_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.create(
            connection="Initial-Connection",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users", None, 1)


def test_users_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.create(
            connection="Initial-Connection",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users", None, 1)


def test_users_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "users.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.users.create(
            connection="Initial-Connection",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users", None, 1)


def test_users_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.create(
            connection="Initial-Connection",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users", None, 1)


def test_users_list_users_by_email() -> None:
    """Test listUsersByEmail endpoint with WireMock"""
    test_id = "users.list_users_by_email.0"
    client = get_client(test_id)
    client.users.list_users_by_email(
        fields="fields",
        include_fields=True,
        email="email",
    )
    verify_request_count(
        test_id, "GET", "/users-by-email", {"fields": "fields", "include_fields": "true", "email": "email"}, 1
    )


def test_users_list_users_by_email_throws_bad_request_error() -> None:
    """Test listUsersByEmail endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.list_users_by_email.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.list_users_by_email(
            email="email",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users-by-email", {"email": "email"}, 1)


def test_users_list_users_by_email_throws_unauthorized_error() -> None:
    """Test listUsersByEmail endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.list_users_by_email.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.list_users_by_email(
            email="email",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users-by-email", {"email": "email"}, 1)


def test_users_list_users_by_email_throws_forbidden_error() -> None:
    """Test listUsersByEmail endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.list_users_by_email.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.list_users_by_email(
            email="email",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users-by-email", {"email": "email"}, 1)


def test_users_list_users_by_email_throws_too_many_requests_error() -> None:
    """Test listUsersByEmail endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.list_users_by_email.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.list_users_by_email(
            email="email",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users-by-email", {"email": "email"}, 1)


def test_users_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "users.get.0"
    client = get_client(test_id)
    client.users.get(
        id="id",
        fields="fields",
        include_fields=True,
    )
    verify_request_count(test_id, "GET", "/users/id", {"fields": "fields", "include_fields": "true"}, 1)


def test_users_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id", None, 1)


def test_users_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id", None, 1)


def test_users_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id", None, 1)


def test_users_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id", None, 1)


def test_users_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id", None, 1)


def test_users_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "users.delete.0"
    client = get_client(test_id)
    client.users.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/users/id", None, 1)


def test_users_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id", None, 1)


def test_users_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id", None, 1)


def test_users_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id", None, 1)


def test_users_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id", None, 1)


def test_users_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "users.update.0"
    client = get_client(test_id)
    client.users.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/users/id", None, 1)


def test_users_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/users/id", None, 1)


def test_users_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/users/id", None, 1)


def test_users_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/users/id", None, 1)


def test_users_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/users/id", None, 1)


def test_users_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/users/id", None, 1)


def test_users_list_consent_signing_keys() -> None:
    """Test listConsentSigningKeys endpoint with WireMock"""
    test_id = "users.list_consent_signing_keys.0"
    client = get_client(test_id)
    client.users.list_consent_signing_keys(
        id="id",
    )
    verify_request_count(test_id, "GET", "/users/id/consent-signing-keys", None, 1)


def test_users_list_consent_signing_keys_throws_bad_request_error() -> None:
    """Test listConsentSigningKeys endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.list_consent_signing_keys.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.list_consent_signing_keys(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/consent-signing-keys", None, 1)


def test_users_list_consent_signing_keys_throws_unauthorized_error() -> None:
    """Test listConsentSigningKeys endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.list_consent_signing_keys.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.list_consent_signing_keys(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/consent-signing-keys", None, 1)


def test_users_list_consent_signing_keys_throws_forbidden_error() -> None:
    """Test listConsentSigningKeys endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.list_consent_signing_keys.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.list_consent_signing_keys(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/consent-signing-keys", None, 1)


def test_users_list_consent_signing_keys_throws_too_many_requests_error() -> None:
    """Test listConsentSigningKeys endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.list_consent_signing_keys.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.list_consent_signing_keys(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/consent-signing-keys", None, 1)


def test_users_get_consent_signing_key() -> None:
    """Test getConsentSigningKey endpoint with WireMock"""
    test_id = "users.get_consent_signing_key.0"
    client = get_client(test_id)
    client.users.get_consent_signing_key(
        id="id",
        kid="kid",
    )
    verify_request_count(test_id, "GET", "/users/id/consent-signing-keys/kid", None, 1)


def test_users_get_consent_signing_key_throws_bad_request_error() -> None:
    """Test getConsentSigningKey endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.get_consent_signing_key.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.get_consent_signing_key(
            id="id",
            kid="kid",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/consent-signing-keys/kid", None, 1)


def test_users_get_consent_signing_key_throws_unauthorized_error() -> None:
    """Test getConsentSigningKey endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.get_consent_signing_key.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.get_consent_signing_key(
            id="id",
            kid="kid",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/consent-signing-keys/kid", None, 1)


def test_users_get_consent_signing_key_throws_forbidden_error() -> None:
    """Test getConsentSigningKey endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.get_consent_signing_key.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.get_consent_signing_key(
            id="id",
            kid="kid",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/consent-signing-keys/kid", None, 1)


def test_users_get_consent_signing_key_throws_not_found_error() -> None:
    """Test getConsentSigningKey endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.get_consent_signing_key.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.get_consent_signing_key(
            id="id",
            kid="kid",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/consent-signing-keys/kid", None, 1)


def test_users_get_consent_signing_key_throws_too_many_requests_error() -> None:
    """Test getConsentSigningKey endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.get_consent_signing_key.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.get_consent_signing_key(
            id="id",
            kid="kid",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/consent-signing-keys/kid", None, 1)


def test_users_delete_consent_signing_key() -> None:
    """Test deleteConsentSigningKey endpoint with WireMock"""
    test_id = "users.delete_consent_signing_key.0"
    client = get_client(test_id)
    client.users.delete_consent_signing_key(
        id="id",
        kid="kid",
    )
    verify_request_count(test_id, "DELETE", "/users/id/consent-signing-keys/kid", None, 1)


def test_users_delete_consent_signing_key_throws_bad_request_error() -> None:
    """Test deleteConsentSigningKey endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.delete_consent_signing_key.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.delete_consent_signing_key(
            id="id",
            kid="kid",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/consent-signing-keys/kid", None, 1)


def test_users_delete_consent_signing_key_throws_unauthorized_error() -> None:
    """Test deleteConsentSigningKey endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.delete_consent_signing_key.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.delete_consent_signing_key(
            id="id",
            kid="kid",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/consent-signing-keys/kid", None, 1)


def test_users_delete_consent_signing_key_throws_forbidden_error() -> None:
    """Test deleteConsentSigningKey endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.delete_consent_signing_key.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.delete_consent_signing_key(
            id="id",
            kid="kid",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/consent-signing-keys/kid", None, 1)


def test_users_delete_consent_signing_key_throws_too_many_requests_error() -> None:
    """Test deleteConsentSigningKey endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.delete_consent_signing_key.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.delete_consent_signing_key(
            id="id",
            kid="kid",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/consent-signing-keys/kid", None, 1)


def test_users_regenerate_recovery_code() -> None:
    """Test regenerateRecoveryCode endpoint with WireMock"""
    test_id = "users.regenerate_recovery_code.0"
    client = get_client(test_id)
    client.users.regenerate_recovery_code(
        id="id",
    )
    verify_request_count(test_id, "POST", "/users/id/recovery-code-regeneration", None, 1)


def test_users_regenerate_recovery_code_throws_bad_request_error() -> None:
    """Test regenerateRecoveryCode endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.regenerate_recovery_code.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.regenerate_recovery_code(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/recovery-code-regeneration", None, 1)


def test_users_regenerate_recovery_code_throws_unauthorized_error() -> None:
    """Test regenerateRecoveryCode endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.regenerate_recovery_code.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.regenerate_recovery_code(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/recovery-code-regeneration", None, 1)


def test_users_regenerate_recovery_code_throws_forbidden_error() -> None:
    """Test regenerateRecoveryCode endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.regenerate_recovery_code.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.regenerate_recovery_code(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/recovery-code-regeneration", None, 1)


def test_users_regenerate_recovery_code_throws_not_found_error() -> None:
    """Test regenerateRecoveryCode endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.regenerate_recovery_code.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.regenerate_recovery_code(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/recovery-code-regeneration", None, 1)


def test_users_revoke_access() -> None:
    """Test revokeAccess endpoint with WireMock"""
    test_id = "users.revoke_access.0"
    client = get_client(test_id)
    client.users.revoke_access(
        id="id",
    )
    verify_request_count(test_id, "POST", "/users/id/revoke-access", None, 1)


def test_users_revoke_access_throws_bad_request_error() -> None:
    """Test revokeAccess endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.revoke_access.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.revoke_access(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/revoke-access", None, 1)


def test_users_revoke_access_throws_unauthorized_error() -> None:
    """Test revokeAccess endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.revoke_access.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.revoke_access(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/revoke-access", None, 1)


def test_users_revoke_access_throws_forbidden_error() -> None:
    """Test revokeAccess endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.revoke_access.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.revoke_access(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/revoke-access", None, 1)


def test_users_revoke_access_throws_too_many_requests_error() -> None:
    """Test revokeAccess endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.revoke_access.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.revoke_access(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/revoke-access", None, 1)
