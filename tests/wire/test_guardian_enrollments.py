import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_guardian_enrollments_create_ticket() -> None:
    """Test createTicket endpoint with WireMock"""
    test_id = "guardian.enrollments.create_ticket.0"
    client = get_client(test_id)
    client.guardian.enrollments.create_ticket(
        user_id="user_id",
    )
    verify_request_count(test_id, "POST", "/guardian/enrollments/ticket", None, 1)


def test_guardian_enrollments_create_ticket_throws_bad_request_error() -> None:
    """Test createTicket endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.enrollments.create_ticket.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.enrollments.create_ticket(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/guardian/enrollments/ticket", None, 1)


def test_guardian_enrollments_create_ticket_throws_unauthorized_error() -> None:
    """Test createTicket endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.enrollments.create_ticket.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.enrollments.create_ticket(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/guardian/enrollments/ticket", None, 1)


def test_guardian_enrollments_create_ticket_throws_forbidden_error() -> None:
    """Test createTicket endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.enrollments.create_ticket.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.enrollments.create_ticket(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/guardian/enrollments/ticket", None, 1)


def test_guardian_enrollments_create_ticket_throws_not_found_error() -> None:
    """Test createTicket endpoint error response (NotFoundError) with WireMock"""
    test_id = "guardian.enrollments.create_ticket.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.guardian.enrollments.create_ticket(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/guardian/enrollments/ticket", None, 1)


def test_guardian_enrollments_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "guardian.enrollments.get.0"
    client = get_client(test_id)
    client.guardian.enrollments.get(
        id="id",
    )
    verify_request_count(test_id, "GET", "/guardian/enrollments/id", None, 1)


def test_guardian_enrollments_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.enrollments.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.enrollments.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/enrollments/id", None, 1)


def test_guardian_enrollments_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.enrollments.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.enrollments.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/enrollments/id", None, 1)


def test_guardian_enrollments_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.enrollments.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.enrollments.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/enrollments/id", None, 1)


def test_guardian_enrollments_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "guardian.enrollments.delete.0"
    client = get_client(test_id)
    client.guardian.enrollments.delete(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/guardian/enrollments/id", None, 1)


def test_guardian_enrollments_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.enrollments.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.enrollments.delete(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/guardian/enrollments/id", None, 1)


def test_guardian_enrollments_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.enrollments.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.enrollments.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/guardian/enrollments/id", None, 1)


def test_guardian_enrollments_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.enrollments.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.enrollments.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/guardian/enrollments/id", None, 1)
