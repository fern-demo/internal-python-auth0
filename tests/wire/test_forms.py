import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_forms_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "forms.list_.0"
    client = get_client(test_id)
    client.forms.list(
        page=1,
        per_page=1,
        include_totals=True,
        hydrate=["flow_count"],
    )
    verify_request_count(
        test_id, "GET", "/forms", {"page": "1", "per_page": "1", "include_totals": "true", "hydrate": "flow_count"}, 1
    )


def test_forms_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "forms.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.forms.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/forms", None, 1)


def test_forms_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "forms.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.forms.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/forms", None, 1)


def test_forms_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "forms.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.forms.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/forms", None, 1)


def test_forms_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "forms.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.forms.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/forms", None, 1)


def test_forms_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "forms.create.0"
    client = get_client(test_id)
    client.forms.create(
        name="name",
    )
    verify_request_count(test_id, "POST", "/forms", None, 1)


def test_forms_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "forms.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.forms.create(
            name="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/forms", None, 1)


def test_forms_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "forms.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.forms.create(
            name="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/forms", None, 1)


def test_forms_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "forms.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.forms.create(
            name="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/forms", None, 1)


def test_forms_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "forms.create.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.forms.create(
            name="x",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/forms", None, 1)


def test_forms_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "forms.get.0"
    client = get_client(test_id)
    client.forms.get(
        id="id",
        hydrate=["flow_count"],
    )
    verify_request_count(test_id, "GET", "/forms/id", {"hydrate": "flow_count"}, 1)


def test_forms_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "forms.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.forms.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/forms/id", None, 1)


def test_forms_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "forms.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.forms.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/forms/id", None, 1)


def test_forms_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "forms.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.forms.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/forms/id", None, 1)


def test_forms_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "forms.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.forms.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/forms/id", None, 1)


def test_forms_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "forms.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.forms.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/forms/id", None, 1)


def test_forms_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "forms.delete.0"
    client = get_client(test_id)
    client.forms.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/forms/id", None, 1)


def test_forms_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "forms.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.forms.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/forms/id", None, 1)


def test_forms_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "forms.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.forms.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/forms/id", None, 1)


def test_forms_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "forms.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.forms.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/forms/id", None, 1)


def test_forms_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "forms.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.forms.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/forms/id", None, 1)


def test_forms_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "forms.update.0"
    client = get_client(test_id)
    client.forms.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/forms/id", None, 1)


def test_forms_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "forms.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.forms.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/forms/id", None, 1)


def test_forms_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "forms.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.forms.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/forms/id", None, 1)


def test_forms_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "forms.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.forms.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/forms/id", None, 1)


def test_forms_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "forms.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.forms.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/forms/id", None, 1)


def test_forms_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "forms.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.forms.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/forms/id", None, 1)
