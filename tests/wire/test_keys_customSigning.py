import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    CustomSigningKeyJwk,
    ForbiddenError,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_keys_customSigning_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "keys.custom_signing.get.0"
    client = get_client(test_id)
    client.keys.custom_signing.get()
    verify_request_count(test_id, "GET", "/keys/custom-signing", None, 1)


def test_keys_customSigning_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "keys.custom_signing.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.keys.custom_signing.get()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/custom-signing", None, 1)


def test_keys_customSigning_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "keys.custom_signing.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.keys.custom_signing.get()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/custom-signing", None, 1)


def test_keys_customSigning_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "keys.custom_signing.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.keys.custom_signing.get()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/custom-signing", None, 1)


def test_keys_customSigning_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "keys.custom_signing.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.keys.custom_signing.get()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/custom-signing", None, 1)


def test_keys_customSigning_set_() -> None:
    """Test set endpoint with WireMock"""
    test_id = "keys.custom_signing.set_.0"
    client = get_client(test_id)
    client.keys.custom_signing.set(
        keys=[
            CustomSigningKeyJwk(
                kty="EC",
            )
        ],
    )
    verify_request_count(test_id, "PUT", "/keys/custom-signing", None, 1)


def test_keys_customSigning_set__throws_bad_request_error() -> None:
    """Test set endpoint error response (BadRequestError) with WireMock"""
    test_id = "keys.custom_signing.set_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.keys.custom_signing.set(
            keys=[
                CustomSigningKeyJwk(
                    kty="EC",
                ),
                CustomSigningKeyJwk(
                    kty="EC",
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/keys/custom-signing", None, 1)


def test_keys_customSigning_set__throws_unauthorized_error() -> None:
    """Test set endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "keys.custom_signing.set_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.keys.custom_signing.set(
            keys=[
                CustomSigningKeyJwk(
                    kty="EC",
                ),
                CustomSigningKeyJwk(
                    kty="EC",
                ),
            ],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/keys/custom-signing", None, 1)


def test_keys_customSigning_set__throws_forbidden_error() -> None:
    """Test set endpoint error response (ForbiddenError) with WireMock"""
    test_id = "keys.custom_signing.set_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.keys.custom_signing.set(
            keys=[
                CustomSigningKeyJwk(
                    kty="EC",
                ),
                CustomSigningKeyJwk(
                    kty="EC",
                ),
            ],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/keys/custom-signing", None, 1)


def test_keys_customSigning_set__throws_too_many_requests_error() -> None:
    """Test set endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "keys.custom_signing.set_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.keys.custom_signing.set(
            keys=[
                CustomSigningKeyJwk(
                    kty="EC",
                ),
                CustomSigningKeyJwk(
                    kty="EC",
                ),
            ],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/keys/custom-signing", None, 1)


def test_keys_customSigning_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "keys.custom_signing.delete.0"
    client = get_client(test_id)
    client.keys.custom_signing.delete()
    verify_request_count(test_id, "DELETE", "/keys/custom-signing", None, 1)


def test_keys_customSigning_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "keys.custom_signing.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.keys.custom_signing.delete()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/keys/custom-signing", None, 1)


def test_keys_customSigning_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "keys.custom_signing.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.keys.custom_signing.delete()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/keys/custom-signing", None, 1)


def test_keys_customSigning_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "keys.custom_signing.delete.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.keys.custom_signing.delete()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/keys/custom-signing", None, 1)
