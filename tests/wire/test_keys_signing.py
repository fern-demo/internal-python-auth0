import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_keys_signing_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "keys.signing.list_.0"
    client = get_client(test_id)
    client.keys.signing.list()
    verify_request_count(test_id, "GET", "/keys/signing", None, 1)


def test_keys_signing_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "keys.signing.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.keys.signing.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/signing", None, 1)


def test_keys_signing_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "keys.signing.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.keys.signing.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/signing", None, 1)


def test_keys_signing_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "keys.signing.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.keys.signing.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/signing", None, 1)


def test_keys_signing_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "keys.signing.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.keys.signing.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/signing", None, 1)


def test_keys_signing_rotate() -> None:
    """Test rotate endpoint with WireMock"""
    test_id = "keys.signing.rotate.0"
    client = get_client(test_id)
    client.keys.signing.rotate()
    verify_request_count(test_id, "POST", "/keys/signing/rotate", None, 1)


def test_keys_signing_rotate_throws_unauthorized_error() -> None:
    """Test rotate endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "keys.signing.rotate.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.keys.signing.rotate()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/signing/rotate", None, 1)


def test_keys_signing_rotate_throws_forbidden_error() -> None:
    """Test rotate endpoint error response (ForbiddenError) with WireMock"""
    test_id = "keys.signing.rotate.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.keys.signing.rotate()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/signing/rotate", None, 1)


def test_keys_signing_rotate_throws_too_many_requests_error() -> None:
    """Test rotate endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "keys.signing.rotate.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.keys.signing.rotate()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/keys/signing/rotate", None, 1)


def test_keys_signing_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "keys.signing.get.0"
    client = get_client(test_id)
    client.keys.signing.get(
        kid="kid",
    )
    verify_request_count(test_id, "GET", "/keys/signing/kid", None, 1)


def test_keys_signing_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "keys.signing.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.keys.signing.get(
            kid="kid",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/signing/kid", None, 1)


def test_keys_signing_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "keys.signing.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.keys.signing.get(
            kid="kid",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/signing/kid", None, 1)


def test_keys_signing_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "keys.signing.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.keys.signing.get(
            kid="kid",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/signing/kid", None, 1)


def test_keys_signing_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "keys.signing.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.keys.signing.get(
            kid="kid",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/signing/kid", None, 1)


def test_keys_signing_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "keys.signing.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.keys.signing.get(
            kid="kid",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/keys/signing/kid", None, 1)


def test_keys_signing_revoke() -> None:
    """Test revoke endpoint with WireMock"""
    test_id = "keys.signing.revoke.0"
    client = get_client(test_id)
    client.keys.signing.revoke(
        kid="kid",
    )
    verify_request_count(test_id, "PUT", "/keys/signing/kid/revoke", None, 1)


def test_keys_signing_revoke_throws_unauthorized_error() -> None:
    """Test revoke endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "keys.signing.revoke.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.keys.signing.revoke(
            kid="kid",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/keys/signing/kid/revoke", None, 1)


def test_keys_signing_revoke_throws_forbidden_error() -> None:
    """Test revoke endpoint error response (ForbiddenError) with WireMock"""
    test_id = "keys.signing.revoke.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.keys.signing.revoke(
            kid="kid",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/keys/signing/kid/revoke", None, 1)


def test_keys_signing_revoke_throws_not_found_error() -> None:
    """Test revoke endpoint error response (NotFoundError) with WireMock"""
    test_id = "keys.signing.revoke.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.keys.signing.revoke(
            kid="kid",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/keys/signing/kid/revoke", None, 1)


def test_keys_signing_revoke_throws_too_many_requests_error() -> None:
    """Test revoke endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "keys.signing.revoke.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.keys.signing.revoke(
            kid="kid",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/keys/signing/kid/revoke", None, 1)
