import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    PatchRateLimitPolicyConfigurationRequestContentZero,
    RateLimitPolicyConfigurationZero,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_rateLimitPolicies_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "rate_limit_policies.list_.0"
    client = get_client(test_id)
    client.rate_limit_policies.list(
        resource="oauth_authentication_api",
        consumer="client",
        consumer_selector="consumer_selector",
        take=1,
        from_="from",
    )
    verify_request_count(
        test_id,
        "GET",
        "/rate-limit-policies",
        {
            "resource": "oauth_authentication_api",
            "consumer": "client",
            "consumer_selector": "consumer_selector",
            "take": "1",
            "from": "from",
        },
        1,
    )


def test_rateLimitPolicies_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "rate_limit_policies.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.rate_limit_policies.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/rate-limit-policies", None, 1)


def test_rateLimitPolicies_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "rate_limit_policies.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.rate_limit_policies.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/rate-limit-policies", None, 1)


def test_rateLimitPolicies_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "rate_limit_policies.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.rate_limit_policies.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/rate-limit-policies", None, 1)


def test_rateLimitPolicies_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "rate_limit_policies.list_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.rate_limit_policies.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/rate-limit-policies", None, 1)


def test_rateLimitPolicies_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "rate_limit_policies.create.0"
    client = get_client(test_id)
    client.rate_limit_policies.create(
        resource="oauth_authentication_api",
        consumer="client",
        consumer_selector="consumer_selector",
        configuration=RateLimitPolicyConfigurationZero(
            action="allow",
        ),
    )
    verify_request_count(test_id, "POST", "/rate-limit-policies", None, 1)


def test_rateLimitPolicies_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "rate_limit_policies.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.rate_limit_policies.create(
            resource="oauth_authentication_api",
            consumer="client",
            consumer_selector="consumer_selector",
            configuration=RateLimitPolicyConfigurationZero(
                action="allow",
            ),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/rate-limit-policies", None, 1)


def test_rateLimitPolicies_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "rate_limit_policies.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.rate_limit_policies.create(
            resource="oauth_authentication_api",
            consumer="client",
            consumer_selector="consumer_selector",
            configuration=RateLimitPolicyConfigurationZero(
                action="allow",
            ),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/rate-limit-policies", None, 1)


def test_rateLimitPolicies_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "rate_limit_policies.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.rate_limit_policies.create(
            resource="oauth_authentication_api",
            consumer="client",
            consumer_selector="consumer_selector",
            configuration=RateLimitPolicyConfigurationZero(
                action="allow",
            ),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/rate-limit-policies", None, 1)


def test_rateLimitPolicies_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "rate_limit_policies.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.rate_limit_policies.create(
            resource="oauth_authentication_api",
            consumer="client",
            consumer_selector="consumer_selector",
            configuration=RateLimitPolicyConfigurationZero(
                action="allow",
            ),
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/rate-limit-policies", None, 1)


def test_rateLimitPolicies_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "rate_limit_policies.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.rate_limit_policies.create(
            resource="oauth_authentication_api",
            consumer="client",
            consumer_selector="consumer_selector",
            configuration=RateLimitPolicyConfigurationZero(
                action="allow",
            ),
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/rate-limit-policies", None, 1)


def test_rateLimitPolicies_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "rate_limit_policies.get.0"
    client = get_client(test_id)
    client.rate_limit_policies.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/rate-limit-policies/id", None, 1)


def test_rateLimitPolicies_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "rate_limit_policies.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.rate_limit_policies.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/rate-limit-policies/id", None, 1)


def test_rateLimitPolicies_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "rate_limit_policies.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.rate_limit_policies.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/rate-limit-policies/id", None, 1)


def test_rateLimitPolicies_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "rate_limit_policies.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.rate_limit_policies.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/rate-limit-policies/id", None, 1)


def test_rateLimitPolicies_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "rate_limit_policies.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.rate_limit_policies.get(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/rate-limit-policies/id", None, 1)


def test_rateLimitPolicies_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "rate_limit_policies.delete.0"
    client = get_client(test_id)
    client.rate_limit_policies.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/rate-limit-policies/id", None, 1)


def test_rateLimitPolicies_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "rate_limit_policies.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.rate_limit_policies.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/rate-limit-policies/id", None, 1)


def test_rateLimitPolicies_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "rate_limit_policies.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.rate_limit_policies.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/rate-limit-policies/id", None, 1)


def test_rateLimitPolicies_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "rate_limit_policies.delete.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.rate_limit_policies.delete(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/rate-limit-policies/id", None, 1)


def test_rateLimitPolicies_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "rate_limit_policies.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.rate_limit_policies.delete(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/rate-limit-policies/id", None, 1)


def test_rateLimitPolicies_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "rate_limit_policies.update.0"
    client = get_client(test_id)
    client.rate_limit_policies.update(
        id="id",
        configuration=PatchRateLimitPolicyConfigurationRequestContentZero(
            action="allow",
        ),
    )
    verify_request_count(test_id, "PATCH", "/rate-limit-policies/id", None, 1)


def test_rateLimitPolicies_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "rate_limit_policies.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.rate_limit_policies.update(
            id="id",
            configuration=PatchRateLimitPolicyConfigurationRequestContentZero(
                action="allow",
            ),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/rate-limit-policies/id", None, 1)


def test_rateLimitPolicies_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "rate_limit_policies.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.rate_limit_policies.update(
            id="id",
            configuration=PatchRateLimitPolicyConfigurationRequestContentZero(
                action="allow",
            ),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/rate-limit-policies/id", None, 1)


def test_rateLimitPolicies_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "rate_limit_policies.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.rate_limit_policies.update(
            id="id",
            configuration=PatchRateLimitPolicyConfigurationRequestContentZero(
                action="allow",
            ),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/rate-limit-policies/id", None, 1)


def test_rateLimitPolicies_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "rate_limit_policies.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.rate_limit_policies.update(
            id="id",
            configuration=PatchRateLimitPolicyConfigurationRequestContentZero(
                action="allow",
            ),
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/rate-limit-policies/id", None, 1)


def test_rateLimitPolicies_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "rate_limit_policies.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.rate_limit_policies.update(
            id="id",
            configuration=PatchRateLimitPolicyConfigurationRequestContentZero(
                action="allow",
            ),
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/rate-limit-policies/id", None, 1)
