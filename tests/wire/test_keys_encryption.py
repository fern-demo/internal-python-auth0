import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_keys_encryption_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "keys.encryption.list_.0"
    client = get_client(test_id)
    client.keys.encryption.list(
        page=1,
        per_page=1,
        include_totals=True,
    )
    verify_request_count(
        test_id, "GET", "/keys/encryption", {"page": "1", "per_page": "1", "include_totals": "true"}, 1
    )


def test_keys_encryption_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "keys.encryption.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.keys.encryption.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/encryption", None, 1)


def test_keys_encryption_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "keys.encryption.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.keys.encryption.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/encryption", None, 1)


def test_keys_encryption_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "keys.encryption.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.keys.encryption.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/encryption", None, 1)


def test_keys_encryption_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "keys.encryption.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.keys.encryption.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/encryption", None, 1)


def test_keys_encryption_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "keys.encryption.create.0"
    client = get_client(test_id)
    client.keys.encryption.create(
        type="customer-provided-root-key",
    )
    verify_request_count(test_id, "POST", "/keys/encryption", None, 1)


def test_keys_encryption_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "keys.encryption.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.keys.encryption.create(
            type="customer-provided-root-key",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/encryption", None, 1)


def test_keys_encryption_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "keys.encryption.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.keys.encryption.create(
            type="customer-provided-root-key",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/encryption", None, 1)


def test_keys_encryption_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "keys.encryption.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.keys.encryption.create(
            type="customer-provided-root-key",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/encryption", None, 1)


def test_keys_encryption_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "keys.encryption.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.keys.encryption.create(
            type="customer-provided-root-key",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/encryption", None, 1)


def test_keys_encryption_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "keys.encryption.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.keys.encryption.create(
            type="customer-provided-root-key",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/encryption", None, 1)


def test_keys_encryption_rekey() -> None:
    """Test rekey endpoint with WireMock"""
    test_id = "keys.encryption.rekey.0"
    client = get_client(test_id)
    client.keys.encryption.rekey()
    verify_request_count(test_id, "POST", "/keys/encryption/rekey", None, 1)


def test_keys_encryption_rekey_throws_unauthorized_error() -> None:
    """Test rekey endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "keys.encryption.rekey.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.keys.encryption.rekey()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/encryption/rekey", None, 1)


def test_keys_encryption_rekey_throws_forbidden_error() -> None:
    """Test rekey endpoint error response (ForbiddenError) with WireMock"""
    test_id = "keys.encryption.rekey.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.keys.encryption.rekey()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/encryption/rekey", None, 1)


def test_keys_encryption_rekey_throws_too_many_requests_error() -> None:
    """Test rekey endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "keys.encryption.rekey.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.keys.encryption.rekey()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/encryption/rekey", None, 1)


def test_keys_encryption_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "keys.encryption.get.0"
    client = get_client(test_id)
    client.keys.encryption.get(
        kid="kid",
    )
    verify_request_count(test_id, "GET", "/keys/encryption/kid", None, 1)


def test_keys_encryption_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "keys.encryption.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.keys.encryption.get(
            kid="kid",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/encryption/kid", None, 1)


def test_keys_encryption_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "keys.encryption.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.keys.encryption.get(
            kid="kid",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/encryption/kid", None, 1)


def test_keys_encryption_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "keys.encryption.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.keys.encryption.get(
            kid="kid",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/encryption/kid", None, 1)


def test_keys_encryption_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "keys.encryption.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.keys.encryption.get(
            kid="kid",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/encryption/kid", None, 1)


def test_keys_encryption_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "keys.encryption.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.keys.encryption.get(
            kid="kid",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/encryption/kid", None, 1)


def test_keys_encryption_import_() -> None:
    """Test import endpoint with WireMock"""
    test_id = "keys.encryption.import_.0"
    client = get_client(test_id)
    client.keys.encryption.import_(
        kid="kid",
        wrapped_key="wrapped_key",
    )
    verify_request_count(test_id, "POST", "/keys/encryption/kid", None, 1)


def test_keys_encryption_import__throws_bad_request_error() -> None:
    """Test import endpoint error response (BadRequestError) with WireMock"""
    test_id = "keys.encryption.import_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.keys.encryption.import_(
            kid="kid",
            wrapped_key="wrapped_key",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/encryption/kid", None, 1)


def test_keys_encryption_import__throws_unauthorized_error() -> None:
    """Test import endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "keys.encryption.import_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.keys.encryption.import_(
            kid="kid",
            wrapped_key="wrapped_key",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/encryption/kid", None, 1)


def test_keys_encryption_import__throws_forbidden_error() -> None:
    """Test import endpoint error response (ForbiddenError) with WireMock"""
    test_id = "keys.encryption.import_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.keys.encryption.import_(
            kid="kid",
            wrapped_key="wrapped_key",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/encryption/kid", None, 1)


def test_keys_encryption_import__throws_conflict_error() -> None:
    """Test import endpoint error response (ConflictError) with WireMock"""
    test_id = "keys.encryption.import_.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.keys.encryption.import_(
            kid="kid",
            wrapped_key="wrapped_key",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/encryption/kid", None, 1)


def test_keys_encryption_import__throws_too_many_requests_error() -> None:
    """Test import endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "keys.encryption.import_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.keys.encryption.import_(
            kid="kid",
            wrapped_key="wrapped_key",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/encryption/kid", None, 1)


def test_keys_encryption_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "keys.encryption.delete.0"
    client = get_client(test_id)
    client.keys.encryption.delete(
        kid="kid",
    )
    verify_request_count(test_id, "DELETE", "/keys/encryption/kid", None, 1)


def test_keys_encryption_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "keys.encryption.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.keys.encryption.delete(
            kid="kid",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/keys/encryption/kid", None, 1)


def test_keys_encryption_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "keys.encryption.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.keys.encryption.delete(
            kid="kid",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/keys/encryption/kid", None, 1)


def test_keys_encryption_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "keys.encryption.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.keys.encryption.delete(
            kid="kid",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/keys/encryption/kid", None, 1)


def test_keys_encryption_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "keys.encryption.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.keys.encryption.delete(
            kid="kid",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/keys/encryption/kid", None, 1)


def test_keys_encryption_create_public_wrapping_key() -> None:
    """Test createPublicWrappingKey endpoint with WireMock"""
    test_id = "keys.encryption.create_public_wrapping_key.0"
    client = get_client(test_id)
    client.keys.encryption.create_public_wrapping_key(
        kid="kid",
    )
    verify_request_count(test_id, "POST", "/keys/encryption/kid/wrapping-key", None, 1)


def test_keys_encryption_create_public_wrapping_key_throws_bad_request_error() -> None:
    """Test createPublicWrappingKey endpoint error response (BadRequestError) with WireMock"""
    test_id = "keys.encryption.create_public_wrapping_key.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.keys.encryption.create_public_wrapping_key(
            kid="kid",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/encryption/kid/wrapping-key", None, 1)


def test_keys_encryption_create_public_wrapping_key_throws_unauthorized_error() -> None:
    """Test createPublicWrappingKey endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "keys.encryption.create_public_wrapping_key.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.keys.encryption.create_public_wrapping_key(
            kid="kid",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/encryption/kid/wrapping-key", None, 1)


def test_keys_encryption_create_public_wrapping_key_throws_forbidden_error() -> None:
    """Test createPublicWrappingKey endpoint error response (ForbiddenError) with WireMock"""
    test_id = "keys.encryption.create_public_wrapping_key.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.keys.encryption.create_public_wrapping_key(
            kid="kid",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/encryption/kid/wrapping-key", None, 1)


def test_keys_encryption_create_public_wrapping_key_throws_conflict_error() -> None:
    """Test createPublicWrappingKey endpoint error response (ConflictError) with WireMock"""
    test_id = "keys.encryption.create_public_wrapping_key.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.keys.encryption.create_public_wrapping_key(
            kid="kid",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/encryption/kid/wrapping-key", None, 1)


def test_keys_encryption_create_public_wrapping_key_throws_too_many_requests_error() -> None:
    """Test createPublicWrappingKey endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "keys.encryption.create_public_wrapping_key.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.keys.encryption.create_public_wrapping_key(
            kid="kid",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/encryption/kid/wrapping-key", None, 1)
