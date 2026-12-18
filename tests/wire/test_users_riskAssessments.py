import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_users_riskAssessments_clear() -> None:
    """Test clear endpoint with WireMock"""
    test_id = "users.risk_assessments.clear.0"
    client = get_client(test_id)
    client.users.risk_assessments.clear(
        id="id",
        connection="connection",
        assessors=["new-device"],
    )
    verify_request_count(test_id, "POST", "/users/id/risk-assessments/clear", None, 1)


def test_users_riskAssessments_clear_throws_bad_request_error() -> None:
    """Test clear endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.risk_assessments.clear.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.risk_assessments.clear(
            id="id",
            connection="x",
            assessors=["new-device", "new-device"],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/risk-assessments/clear", None, 1)


def test_users_riskAssessments_clear_throws_unauthorized_error() -> None:
    """Test clear endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.risk_assessments.clear.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.risk_assessments.clear(
            id="id",
            connection="x",
            assessors=["new-device", "new-device"],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/risk-assessments/clear", None, 1)


def test_users_riskAssessments_clear_throws_forbidden_error() -> None:
    """Test clear endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.risk_assessments.clear.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.risk_assessments.clear(
            id="id",
            connection="x",
            assessors=["new-device", "new-device"],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/risk-assessments/clear", None, 1)


def test_users_riskAssessments_clear_throws_too_many_requests_error() -> None:
    """Test clear endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "users.risk_assessments.clear.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.users.risk_assessments.clear(
            id="id",
            connection="x",
            assessors=["new-device", "new-device"],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/users/id/risk-assessments/clear", None, 1)
