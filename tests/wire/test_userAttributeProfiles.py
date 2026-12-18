import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
    UserAttributeProfileUserAttributeAdditionalProperties,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_userAttributeProfiles_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "user_attribute_profiles.list_.0"
    client = get_client(test_id)
    client.user_attribute_profiles.list(
        from_="from",
        take=1,
    )
    verify_request_count(test_id, "GET", "/user-attribute-profiles", {"from": "from", "take": "1"}, 1)


def test_userAttributeProfiles_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "user_attribute_profiles.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.user_attribute_profiles.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-attribute-profiles", None, 1)


def test_userAttributeProfiles_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user_attribute_profiles.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.user_attribute_profiles.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-attribute-profiles", None, 1)


def test_userAttributeProfiles_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "user_attribute_profiles.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.user_attribute_profiles.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-attribute-profiles", None, 1)


def test_userAttributeProfiles_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user_attribute_profiles.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.user_attribute_profiles.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-attribute-profiles", None, 1)


def test_userAttributeProfiles_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "user_attribute_profiles.create.0"
    client = get_client(test_id)
    client.user_attribute_profiles.create(
        name="name",
        user_attributes={
            "key": UserAttributeProfileUserAttributeAdditionalProperties(
                description="description",
                label="label",
                profile_required=True,
                auth_0_mapping="auth0_mapping",
            )
        },
    )
    verify_request_count(test_id, "POST", "/user-attribute-profiles", None, 1)


def test_userAttributeProfiles_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "user_attribute_profiles.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.user_attribute_profiles.create(
            name="x",
            user_attributes={
                "user_attributes": UserAttributeProfileUserAttributeAdditionalProperties(
                    description="x",
                    label="x",
                    profile_required=True,
                    auth_0_mapping="x",
                )
            },
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/user-attribute-profiles", None, 1)


def test_userAttributeProfiles_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user_attribute_profiles.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.user_attribute_profiles.create(
            name="x",
            user_attributes={
                "user_attributes": UserAttributeProfileUserAttributeAdditionalProperties(
                    description="x",
                    label="x",
                    profile_required=True,
                    auth_0_mapping="x",
                )
            },
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/user-attribute-profiles", None, 1)


def test_userAttributeProfiles_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "user_attribute_profiles.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.user_attribute_profiles.create(
            name="x",
            user_attributes={
                "user_attributes": UserAttributeProfileUserAttributeAdditionalProperties(
                    description="x",
                    label="x",
                    profile_required=True,
                    auth_0_mapping="x",
                )
            },
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/user-attribute-profiles", None, 1)


def test_userAttributeProfiles_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "user_attribute_profiles.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.user_attribute_profiles.create(
            name="x",
            user_attributes={
                "user_attributes": UserAttributeProfileUserAttributeAdditionalProperties(
                    description="x",
                    label="x",
                    profile_required=True,
                    auth_0_mapping="x",
                )
            },
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/user-attribute-profiles", None, 1)


def test_userAttributeProfiles_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user_attribute_profiles.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.user_attribute_profiles.create(
            name="x",
            user_attributes={
                "user_attributes": UserAttributeProfileUserAttributeAdditionalProperties(
                    description="x",
                    label="x",
                    profile_required=True,
                    auth_0_mapping="x",
                )
            },
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/user-attribute-profiles", None, 1)


def test_userAttributeProfiles_list_templates() -> None:
    """Test listTemplates endpoint with WireMock"""
    test_id = "user_attribute_profiles.list_templates.0"
    client = get_client(test_id)
    client.user_attribute_profiles.list_templates()
    verify_request_count(test_id, "GET", "/user-attribute-profiles/templates", None, 1)


def test_userAttributeProfiles_list_templates_throws_unauthorized_error() -> None:
    """Test listTemplates endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user_attribute_profiles.list_templates.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.user_attribute_profiles.list_templates()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-attribute-profiles/templates", None, 1)


def test_userAttributeProfiles_list_templates_throws_forbidden_error() -> None:
    """Test listTemplates endpoint error response (ForbiddenError) with WireMock"""
    test_id = "user_attribute_profiles.list_templates.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.user_attribute_profiles.list_templates()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-attribute-profiles/templates", None, 1)


def test_userAttributeProfiles_list_templates_throws_too_many_requests_error() -> None:
    """Test listTemplates endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user_attribute_profiles.list_templates.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.user_attribute_profiles.list_templates()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-attribute-profiles/templates", None, 1)


def test_userAttributeProfiles_get_template() -> None:
    """Test getTemplate endpoint with WireMock"""
    test_id = "user_attribute_profiles.get_template.0"
    client = get_client(test_id)
    client.user_attribute_profiles.get_template(
        id="id",
    )
    verify_request_count(test_id, "GET", "/user-attribute-profiles/templates/id", None, 1)


def test_userAttributeProfiles_get_template_throws_unauthorized_error() -> None:
    """Test getTemplate endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user_attribute_profiles.get_template.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.user_attribute_profiles.get_template(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-attribute-profiles/templates/id", None, 1)


def test_userAttributeProfiles_get_template_throws_forbidden_error() -> None:
    """Test getTemplate endpoint error response (ForbiddenError) with WireMock"""
    test_id = "user_attribute_profiles.get_template.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.user_attribute_profiles.get_template(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-attribute-profiles/templates/id", None, 1)


def test_userAttributeProfiles_get_template_throws_not_found_error() -> None:
    """Test getTemplate endpoint error response (NotFoundError) with WireMock"""
    test_id = "user_attribute_profiles.get_template.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.user_attribute_profiles.get_template(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-attribute-profiles/templates/id", None, 1)


def test_userAttributeProfiles_get_template_throws_too_many_requests_error() -> None:
    """Test getTemplate endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user_attribute_profiles.get_template.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.user_attribute_profiles.get_template(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-attribute-profiles/templates/id", None, 1)


def test_userAttributeProfiles_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "user_attribute_profiles.get.0"
    client = get_client(test_id)
    client.user_attribute_profiles.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/user-attribute-profiles/id", None, 1)


def test_userAttributeProfiles_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user_attribute_profiles.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.user_attribute_profiles.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-attribute-profiles/id", None, 1)


def test_userAttributeProfiles_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "user_attribute_profiles.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.user_attribute_profiles.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-attribute-profiles/id", None, 1)


def test_userAttributeProfiles_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "user_attribute_profiles.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.user_attribute_profiles.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-attribute-profiles/id", None, 1)


def test_userAttributeProfiles_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user_attribute_profiles.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.user_attribute_profiles.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/user-attribute-profiles/id", None, 1)


def test_userAttributeProfiles_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "user_attribute_profiles.delete.0"
    client = get_client(test_id)
    client.user_attribute_profiles.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/user-attribute-profiles/id", None, 1)


def test_userAttributeProfiles_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user_attribute_profiles.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.user_attribute_profiles.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/user-attribute-profiles/id", None, 1)


def test_userAttributeProfiles_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "user_attribute_profiles.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.user_attribute_profiles.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/user-attribute-profiles/id", None, 1)


def test_userAttributeProfiles_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user_attribute_profiles.delete.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.user_attribute_profiles.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/user-attribute-profiles/id", None, 1)


def test_userAttributeProfiles_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "user_attribute_profiles.update.0"
    client = get_client(test_id)
    client.user_attribute_profiles.update(
        id="id",
    )
    verify_request_count(test_id, "PATCH", "/user-attribute-profiles/id", None, 1)


def test_userAttributeProfiles_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "user_attribute_profiles.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.user_attribute_profiles.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/user-attribute-profiles/id", None, 1)


def test_userAttributeProfiles_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user_attribute_profiles.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.user_attribute_profiles.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/user-attribute-profiles/id", None, 1)


def test_userAttributeProfiles_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "user_attribute_profiles.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.user_attribute_profiles.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/user-attribute-profiles/id", None, 1)


def test_userAttributeProfiles_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "user_attribute_profiles.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.user_attribute_profiles.update(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/user-attribute-profiles/id", None, 1)


def test_userAttributeProfiles_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user_attribute_profiles.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.user_attribute_profiles.update(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/user-attribute-profiles/id", None, 1)
