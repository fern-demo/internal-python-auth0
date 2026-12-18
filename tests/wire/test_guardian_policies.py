import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_guardian_policies_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "guardian.policies.list_.0"
    client = get_client(test_id)
    client.guardian.policies.list()
    verify_request_count(test_id, "GET", "/guardian/policies", None, 1)


def test_guardian_policies_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.policies.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.policies.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/policies", None, 1)


def test_guardian_policies_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.policies.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.policies.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/policies", None, 1)


def test_guardian_policies_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.policies.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.policies.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/policies", None, 1)


def test_guardian_policies_set_() -> None:
    """Test set endpoint with WireMock"""
    test_id = "guardian.policies.set_.0"
    client = get_client(test_id)
    client.guardian.policies.set(
        request=["all-applications"],
    )
    verify_request_count(test_id, "PUT", "/guardian/policies", None, 1)


def test_guardian_policies_set__throws_bad_request_error() -> None:
    """Test set endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.policies.set_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.policies.set(
            request=["all-applications", "all-applications"],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/policies", None, 1)


def test_guardian_policies_set__throws_unauthorized_error() -> None:
    """Test set endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.policies.set_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.policies.set(
            request=["all-applications", "all-applications"],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/policies", None, 1)


def test_guardian_policies_set__throws_forbidden_error() -> None:
    """Test set endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.policies.set_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.policies.set(
            request=["all-applications", "all-applications"],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/policies", None, 1)
