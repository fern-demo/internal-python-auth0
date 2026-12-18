import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    TooManyRequestsError,
    TwilioProviderCredentials,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_branding_phone_providers_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "branding.phone.providers.list_.0"
    client = get_client(test_id)
    client.branding.phone.providers.list(
        disabled=True,
    )
    verify_request_count(test_id, "GET", "/branding/phone/providers", {"disabled": "true"}, 1)


def test_branding_phone_providers_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "branding.phone.providers.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.branding.phone.providers.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/phone/providers", None, 1)


def test_branding_phone_providers_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.phone.providers.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.phone.providers.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/phone/providers", None, 1)


def test_branding_phone_providers_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.phone.providers.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.phone.providers.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/phone/providers", None, 1)


def test_branding_phone_providers_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.phone.providers.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.phone.providers.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/phone/providers", None, 1)


def test_branding_phone_providers_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "branding.phone.providers.create.0"
    client = get_client(test_id)
    client.branding.phone.providers.create(
        name="twilio",
        credentials=TwilioProviderCredentials(
            auth_token="auth_token",
        ),
    )
    verify_request_count(test_id, "POST", "/branding/phone/providers", None, 1)


def test_branding_phone_providers_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "branding.phone.providers.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.branding.phone.providers.create(
            name="twilio",
            credentials=TwilioProviderCredentials(
                auth_token="x",
            ),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/providers", None, 1)


def test_branding_phone_providers_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.phone.providers.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.phone.providers.create(
            name="twilio",
            credentials=TwilioProviderCredentials(
                auth_token="x",
            ),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/providers", None, 1)


def test_branding_phone_providers_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.phone.providers.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.phone.providers.create(
            name="twilio",
            credentials=TwilioProviderCredentials(
                auth_token="x",
            ),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/providers", None, 1)


def test_branding_phone_providers_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "branding.phone.providers.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.branding.phone.providers.create(
            name="twilio",
            credentials=TwilioProviderCredentials(
                auth_token="x",
            ),
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/providers", None, 1)


def test_branding_phone_providers_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.phone.providers.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.phone.providers.create(
            name="twilio",
            credentials=TwilioProviderCredentials(
                auth_token="x",
            ),
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/providers", None, 1)


def test_branding_phone_providers_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "branding.phone.providers.get.0"
    client = get_client(test_id)
    client.branding.phone.providers.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/branding/phone/providers/id", None, 1)


def test_branding_phone_providers_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "branding.phone.providers.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.branding.phone.providers.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/phone/providers/id", None, 1)


def test_branding_phone_providers_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.phone.providers.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.phone.providers.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/phone/providers/id", None, 1)


def test_branding_phone_providers_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.phone.providers.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.phone.providers.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/phone/providers/id", None, 1)


def test_branding_phone_providers_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "branding.phone.providers.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.branding.phone.providers.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/phone/providers/id", None, 1)


def test_branding_phone_providers_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.phone.providers.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.phone.providers.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/phone/providers/id", None, 1)


def test_branding_phone_providers_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "branding.phone.providers.delete.0"
    client = get_client(test_id)
    client.branding.phone.providers.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/branding/phone/providers/id", None, 1)


def test_branding_phone_providers_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.phone.providers.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.phone.providers.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/branding/phone/providers/id", None, 1)


def test_branding_phone_providers_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.phone.providers.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.phone.providers.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/branding/phone/providers/id", None, 1)


def test_branding_phone_providers_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "branding.phone.providers.delete.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.branding.phone.providers.delete(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/branding/phone/providers/id", None, 1)


def test_branding_phone_providers_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.phone.providers.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.phone.providers.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/branding/phone/providers/id", None, 1)


def test_branding_phone_providers_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "branding.phone.providers.update.0"
    client = get_client(test_id)
    client.branding.phone.providers.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/branding/phone/providers/id", None, 1)


def test_branding_phone_providers_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "branding.phone.providers.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.branding.phone.providers.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/phone/providers/id", None, 1)


def test_branding_phone_providers_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.phone.providers.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.phone.providers.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/phone/providers/id", None, 1)


def test_branding_phone_providers_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.phone.providers.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.phone.providers.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/phone/providers/id", None, 1)


def test_branding_phone_providers_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "branding.phone.providers.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.branding.phone.providers.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/phone/providers/id", None, 1)


def test_branding_phone_providers_update_throws_conflict_error() -> None:
    """Test update endpoint error response (ConflictError) with WireMock"""
    test_id = "branding.phone.providers.update.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.branding.phone.providers.update(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/phone/providers/id", None, 1)


def test_branding_phone_providers_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.phone.providers.update.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.phone.providers.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/phone/providers/id", None, 1)


def test_branding_phone_providers_test() -> None:
    """Test test endpoint with WireMock"""
    test_id = "branding.phone.providers.test.0"
    client = get_client(test_id)
    client.branding.phone.providers.test(
        id="id",
        to="to",
    )
    verify_request_count(test_id, "POST", "/branding/phone/providers/id/try", None, 1)


def test_branding_phone_providers_test_throws_bad_request_error() -> None:
    """Test test endpoint error response (BadRequestError) with WireMock"""
    test_id = "branding.phone.providers.test.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.branding.phone.providers.test(
            id="id",
            to="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/providers/id/try", None, 1)


def test_branding_phone_providers_test_throws_unauthorized_error() -> None:
    """Test test endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.phone.providers.test.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.phone.providers.test(
            id="id",
            to="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/providers/id/try", None, 1)


def test_branding_phone_providers_test_throws_forbidden_error() -> None:
    """Test test endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.phone.providers.test.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.phone.providers.test(
            id="id",
            to="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/providers/id/try", None, 1)


def test_branding_phone_providers_test_throws_not_found_error() -> None:
    """Test test endpoint error response (NotFoundError) with WireMock"""
    test_id = "branding.phone.providers.test.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.branding.phone.providers.test(
            id="id",
            to="x",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/providers/id/try", None, 1)


def test_branding_phone_providers_test_throws_conflict_error() -> None:
    """Test test endpoint error response (ConflictError) with WireMock"""
    test_id = "branding.phone.providers.test.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.branding.phone.providers.test(
            id="id",
            to="x",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/providers/id/try", None, 1)


def test_branding_phone_providers_test_throws_too_many_requests_error() -> None:
    """Test test endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.phone.providers.test.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.phone.providers.test(
            id="id",
            to="x",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/phone/providers/id/try", None, 1)
