import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    SetUserAuthenticationMethods,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_users_authenticationMethods_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "users.authentication_methods.list_.0"
    client = get_client(test_id)
    client.users.authentication_methods.list(
        id="id",
        page=1,
        per_page=1,
        include_totals=True,
    )
    verify_request_count(
        test_id, "GET", "/users/id/authentication-methods", {"page": "1", "per_page": "1", "include_totals": "true"}, 1
    )


def test_users_authenticationMethods_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.authentication_methods.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.authentication_methods.list(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.authentication_methods.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.authentication_methods.list(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.authentication_methods.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.authentication_methods.list(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.authentication_methods.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.authentication_methods.list(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.authentication_methods.list_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.authentication_methods.list(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "users.authentication_methods.create.0"
    client = get_client(test_id)
    client.users.authentication_methods.create(
        id="id",
        type="phone",
    )
    verify_request_count(test_id, "POST", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.authentication_methods.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.authentication_methods.create(
            id="id",
            type="phone",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.authentication_methods.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.authentication_methods.create(
            id="id",
            type="phone",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.authentication_methods.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.authentication_methods.create(
            id="id",
            type="phone",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.authentication_methods.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.authentication_methods.create(
            id="id",
            type="phone",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "users.authentication_methods.create.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.users.authentication_methods.create(
            id="id",
            type="phone",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.authentication_methods.create.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.authentication_methods.create(
            id="id",
            type="phone",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_set_() -> None:
    """Test set endpoint with WireMock"""
    test_id = "users.authentication_methods.set_.0"
    client = get_client(test_id)
    client.users.authentication_methods.set(
        id="id",
        request=[
            SetUserAuthenticationMethods(
                type="phone",
            )
        ],
    )
    verify_request_count(test_id, "PUT", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_set__throws_bad_request_error() -> None:
    """Test set endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.authentication_methods.set_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.authentication_methods.set(
            id="id",
            request=[
                SetUserAuthenticationMethods(
                    type="phone",
                ),
                SetUserAuthenticationMethods(
                    type="phone",
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_set__throws_unauthorized_error() -> None:
    """Test set endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.authentication_methods.set_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.authentication_methods.set(
            id="id",
            request=[
                SetUserAuthenticationMethods(
                    type="phone",
                ),
                SetUserAuthenticationMethods(
                    type="phone",
                ),
            ],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_set__throws_forbidden_error() -> None:
    """Test set endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.authentication_methods.set_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.authentication_methods.set(
            id="id",
            request=[
                SetUserAuthenticationMethods(
                    type="phone",
                ),
                SetUserAuthenticationMethods(
                    type="phone",
                ),
            ],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_set__throws_conflict_error() -> None:
    """Test set endpoint error response (ConflictError) with WireMock"""
    test_id = "users.authentication_methods.set_.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.users.authentication_methods.set(
            id="id",
            request=[
                SetUserAuthenticationMethods(
                    type="phone",
                ),
                SetUserAuthenticationMethods(
                    type="phone",
                ),
            ],
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_set__throws_too_many_requests_error() -> None:
    """Test set endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.authentication_methods.set_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.authentication_methods.set(
            id="id",
            request=[
                SetUserAuthenticationMethods(
                    type="phone",
                ),
                SetUserAuthenticationMethods(
                    type="phone",
                ),
            ],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_delete_all() -> None:
    """Test deleteAll endpoint with WireMock"""
    test_id = "users.authentication_methods.delete_all.0"
    client = get_client(test_id)
    client.users.authentication_methods.delete_all(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_delete_all_throws_bad_request_error() -> None:
    """Test deleteAll endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.authentication_methods.delete_all.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.authentication_methods.delete_all(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_delete_all_throws_unauthorized_error() -> None:
    """Test deleteAll endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.authentication_methods.delete_all.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.authentication_methods.delete_all(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_delete_all_throws_forbidden_error() -> None:
    """Test deleteAll endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.authentication_methods.delete_all.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.authentication_methods.delete_all(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_delete_all_throws_too_many_requests_error() -> None:
    """Test deleteAll endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.authentication_methods.delete_all.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.authentication_methods.delete_all(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/authentication-methods", None, 1)


def test_users_authenticationMethods_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "users.authentication_methods.get.0"
    client = get_client(test_id)
    client.users.authentication_methods.get(
        id="id",
        authentication_method_id="authentication_method_id",
    )
    verify_request_count(test_id, "GET", "/users/id/authentication-methods/authentication_method_id", None, 1)


def test_users_authenticationMethods_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.authentication_methods.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.authentication_methods.get(
            id="id",
            authentication_method_id="authentication_method_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/authentication-methods/authentication_method_id", None, 1)


def test_users_authenticationMethods_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.authentication_methods.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.authentication_methods.get(
            id="id",
            authentication_method_id="authentication_method_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/authentication-methods/authentication_method_id", None, 1)


def test_users_authenticationMethods_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.authentication_methods.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.authentication_methods.get(
            id="id",
            authentication_method_id="authentication_method_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/authentication-methods/authentication_method_id", None, 1)


def test_users_authenticationMethods_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.authentication_methods.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.authentication_methods.get(
            id="id",
            authentication_method_id="authentication_method_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/authentication-methods/authentication_method_id", None, 1)


def test_users_authenticationMethods_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.authentication_methods.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.authentication_methods.get(
            id="id",
            authentication_method_id="authentication_method_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/users/id/authentication-methods/authentication_method_id", None, 1)


def test_users_authenticationMethods_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "users.authentication_methods.delete.0"
    client = get_client(test_id)
    client.users.authentication_methods.delete(
        id="id",
        authentication_method_id="authentication_method_id",
    )
    verify_request_count(test_id, "DELETE", "/users/id/authentication-methods/authentication_method_id", None, 1)


def test_users_authenticationMethods_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.authentication_methods.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.authentication_methods.delete(
            id="id",
            authentication_method_id="authentication_method_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/authentication-methods/authentication_method_id", None, 1)


def test_users_authenticationMethods_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.authentication_methods.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.authentication_methods.delete(
            id="id",
            authentication_method_id="authentication_method_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/authentication-methods/authentication_method_id", None, 1)


def test_users_authenticationMethods_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.authentication_methods.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.authentication_methods.delete(
            id="id",
            authentication_method_id="authentication_method_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/authentication-methods/authentication_method_id", None, 1)


def test_users_authenticationMethods_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.authentication_methods.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.authentication_methods.delete(
            id="id",
            authentication_method_id="authentication_method_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/authentication-methods/authentication_method_id", None, 1)


def test_users_authenticationMethods_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.authentication_methods.delete.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.authentication_methods.delete(
            id="id",
            authentication_method_id="authentication_method_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/users/id/authentication-methods/authentication_method_id", None, 1)


def test_users_authenticationMethods_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "users.authentication_methods.update.0"
    client = get_client(test_id)
    client.users.authentication_methods.update(
        id="id",
        authentication_method_id="authentication_method_id",
    )
    verify_request_count(test_id, "PATCH", "/users/id/authentication-methods/authentication_method_id", None, 1)


def test_users_authenticationMethods_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.authentication_methods.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.authentication_methods.update(
            id="id",
            authentication_method_id="authentication_method_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/users/id/authentication-methods/authentication_method_id", None, 1)


def test_users_authenticationMethods_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.authentication_methods.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.authentication_methods.update(
            id="id",
            authentication_method_id="authentication_method_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/users/id/authentication-methods/authentication_method_id", None, 1)


def test_users_authenticationMethods_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.authentication_methods.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.authentication_methods.update(
            id="id",
            authentication_method_id="authentication_method_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/users/id/authentication-methods/authentication_method_id", None, 1)


def test_users_authenticationMethods_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.authentication_methods.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.authentication_methods.update(
            id="id",
            authentication_method_id="authentication_method_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/users/id/authentication-methods/authentication_method_id", None, 1)


def test_users_authenticationMethods_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.authentication_methods.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.authentication_methods.update(
            id="id",
            authentication_method_id="authentication_method_id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/users/id/authentication-methods/authentication_method_id", None, 1)
