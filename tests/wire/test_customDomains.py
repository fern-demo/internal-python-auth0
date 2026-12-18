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


def test_customDomains_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "custom_domains.list_.0"
    client = get_client(test_id)
    client.custom_domains.list(
        q="q",
        fields="fields",
        include_fields=True,
        sort="sort",
    )
    verify_request_count(
        test_id, "GET", "/custom-domains", {"q": "q", "fields": "fields", "include_fields": "true", "sort": "sort"}, 1
    )


def test_customDomains_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "custom_domains.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.custom_domains.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/custom-domains", None, 1)


def test_customDomains_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "custom_domains.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.custom_domains.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/custom-domains", None, 1)


def test_customDomains_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "custom_domains.list_.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.custom_domains.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/custom-domains", None, 1)


def test_customDomains_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "custom_domains.create.0"
    client = get_client(test_id)
    client.custom_domains.create(
        domain="domain",
        type="auth0_managed_certs",
    )
    verify_request_count(test_id, "POST", "/custom-domains", None, 1)


def test_customDomains_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "custom_domains.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.custom_domains.create(
            domain="foo",
            type="auth0_managed_certs",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/custom-domains", None, 1)


def test_customDomains_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "custom_domains.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.custom_domains.create(
            domain="foo",
            type="auth0_managed_certs",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/custom-domains", None, 1)


def test_customDomains_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "custom_domains.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.custom_domains.create(
            domain="foo",
            type="auth0_managed_certs",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/custom-domains", None, 1)


def test_customDomains_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "custom_domains.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.custom_domains.create(
            domain="foo",
            type="auth0_managed_certs",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/custom-domains", None, 1)


def test_customDomains_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "custom_domains.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.custom_domains.create(
            domain="foo",
            type="auth0_managed_certs",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/custom-domains", None, 1)


def test_customDomains_get_default() -> None:
    """Test getDefault endpoint with WireMock"""
    test_id = "custom_domains.get_default.0"
    client = get_client(test_id)
    client.custom_domains.get_default()
    verify_request_count(test_id, "GET", "/custom-domains/default", None, 1)


def test_customDomains_get_default_throws_unauthorized_error() -> None:
    """Test getDefault endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "custom_domains.get_default.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.custom_domains.get_default()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/custom-domains/default", None, 1)


def test_customDomains_get_default_throws_forbidden_error() -> None:
    """Test getDefault endpoint error response (ForbiddenError) with WireMock"""
    test_id = "custom_domains.get_default.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.custom_domains.get_default()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/custom-domains/default", None, 1)


def test_customDomains_get_default_throws_too_many_requests_error() -> None:
    """Test getDefault endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "custom_domains.get_default.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.custom_domains.get_default()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/custom-domains/default", None, 1)


def test_customDomains_set_default() -> None:
    """Test setDefault endpoint with WireMock"""
    test_id = "custom_domains.set_default.0"
    client = get_client(test_id)
    client.custom_domains.set_default(
        domain="domain",
    )
    verify_request_count(test_id, "PATCH", "/custom-domains/default", None, 1)


def test_customDomains_set_default_throws_bad_request_error() -> None:
    """Test setDefault endpoint error response (BadRequestError) with WireMock"""
    test_id = "custom_domains.set_default.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.custom_domains.set_default(
            domain="foo",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/custom-domains/default", None, 1)


def test_customDomains_set_default_throws_forbidden_error() -> None:
    """Test setDefault endpoint error response (ForbiddenError) with WireMock"""
    test_id = "custom_domains.set_default.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.custom_domains.set_default(
            domain="foo",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/custom-domains/default", None, 1)


def test_customDomains_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "custom_domains.get.0"
    client = get_client(test_id)
    client.custom_domains.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/custom-domains/id", None, 1)


def test_customDomains_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "custom_domains.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.custom_domains.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/custom-domains/id", None, 1)


def test_customDomains_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "custom_domains.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.custom_domains.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/custom-domains/id", None, 1)


def test_customDomains_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "custom_domains.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.custom_domains.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/custom-domains/id", None, 1)


def test_customDomains_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "custom_domains.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.custom_domains.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/custom-domains/id", None, 1)


def test_customDomains_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "custom_domains.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.custom_domains.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/custom-domains/id", None, 1)


def test_customDomains_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "custom_domains.delete.0"
    client = get_client(test_id)
    client.custom_domains.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/custom-domains/id", None, 1)


def test_customDomains_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "custom_domains.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.custom_domains.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/custom-domains/id", None, 1)


def test_customDomains_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "custom_domains.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.custom_domains.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/custom-domains/id", None, 1)


def test_customDomains_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "custom_domains.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.custom_domains.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/custom-domains/id", None, 1)


def test_customDomains_delete_throws_conflict_error() -> None:
    """Test delete endpoint error response (ConflictError) with WireMock"""
    test_id = "custom_domains.delete.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.custom_domains.delete(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/custom-domains/id", None, 1)


def test_customDomains_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "custom_domains.delete.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.custom_domains.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/custom-domains/id", None, 1)


def test_customDomains_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "custom_domains.update.0"
    client = get_client(test_id)
    client.custom_domains.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/custom-domains/id", None, 1)


def test_customDomains_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "custom_domains.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.custom_domains.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/custom-domains/id", None, 1)


def test_customDomains_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "custom_domains.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.custom_domains.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/custom-domains/id", None, 1)


def test_customDomains_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "custom_domains.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.custom_domains.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/custom-domains/id", None, 1)


def test_customDomains_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "custom_domains.update.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.custom_domains.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/custom-domains/id", None, 1)


def test_customDomains_test() -> None:
    """Test test endpoint with WireMock"""
    test_id = "custom_domains.test.0"
    client = get_client(test_id)
    client.custom_domains.test(
        id="id",
    )
    verify_request_count(test_id, "POST", "/custom-domains/id/test", None, 1)


def test_customDomains_test_throws_bad_request_error() -> None:
    """Test test endpoint error response (BadRequestError) with WireMock"""
    test_id = "custom_domains.test.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.custom_domains.test(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/custom-domains/id/test", None, 1)


def test_customDomains_test_throws_unauthorized_error() -> None:
    """Test test endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "custom_domains.test.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.custom_domains.test(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/custom-domains/id/test", None, 1)


def test_customDomains_test_throws_forbidden_error() -> None:
    """Test test endpoint error response (ForbiddenError) with WireMock"""
    test_id = "custom_domains.test.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.custom_domains.test(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/custom-domains/id/test", None, 1)


def test_customDomains_test_throws_not_found_error() -> None:
    """Test test endpoint error response (NotFoundError) with WireMock"""
    test_id = "custom_domains.test.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.custom_domains.test(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/custom-domains/id/test", None, 1)


def test_customDomains_test_throws_conflict_error() -> None:
    """Test test endpoint error response (ConflictError) with WireMock"""
    test_id = "custom_domains.test.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.custom_domains.test(
            id="id",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/custom-domains/id/test", None, 1)


def test_customDomains_verify() -> None:
    """Test verify endpoint with WireMock"""
    test_id = "custom_domains.verify.0"
    client = get_client(test_id)
    client.custom_domains.verify(
        id="id",
    )
    verify_request_count(test_id, "POST", "/custom-domains/id/verify", None, 1)


def test_customDomains_verify_throws_bad_request_error() -> None:
    """Test verify endpoint error response (BadRequestError) with WireMock"""
    test_id = "custom_domains.verify.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.custom_domains.verify(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/custom-domains/id/verify", None, 1)


def test_customDomains_verify_throws_unauthorized_error() -> None:
    """Test verify endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "custom_domains.verify.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.custom_domains.verify(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/custom-domains/id/verify", None, 1)


def test_customDomains_verify_throws_forbidden_error() -> None:
    """Test verify endpoint error response (ForbiddenError) with WireMock"""
    test_id = "custom_domains.verify.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.custom_domains.verify(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/custom-domains/id/verify", None, 1)


def test_customDomains_verify_throws_not_found_error() -> None:
    """Test verify endpoint error response (NotFoundError) with WireMock"""
    test_id = "custom_domains.verify.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.custom_domains.verify(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/custom-domains/id/verify", None, 1)


def test_customDomains_verify_throws_too_many_requests_error() -> None:
    """Test verify endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "custom_domains.verify.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.custom_domains.verify(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/custom-domains/id/verify", None, 1)
