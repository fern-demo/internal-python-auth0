import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_anomaly_blocks_check_ip() -> None:
    """Test checkIp endpoint with WireMock"""
    test_id = "anomaly.blocks.check_ip.0"
    client = get_client(test_id)
    client.anomaly.blocks.check_ip(
        id="id",
    )
    verify_request_count(test_id, "GET", "/anomaly/blocks/ips/id", None, 1)


def test_anomaly_blocks_check_ip_throws_bad_request_error() -> None:
    """Test checkIp endpoint error response (BadRequestError) with WireMock"""
    test_id = "anomaly.blocks.check_ip.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.anomaly.blocks.check_ip(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/anomaly/blocks/ips/id", None, 1)


def test_anomaly_blocks_check_ip_throws_unauthorized_error() -> None:
    """Test checkIp endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "anomaly.blocks.check_ip.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.anomaly.blocks.check_ip(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/anomaly/blocks/ips/id", None, 1)


def test_anomaly_blocks_check_ip_throws_forbidden_error() -> None:
    """Test checkIp endpoint error response (ForbiddenError) with WireMock"""
    test_id = "anomaly.blocks.check_ip.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.anomaly.blocks.check_ip(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/anomaly/blocks/ips/id", None, 1)


def test_anomaly_blocks_check_ip_throws_not_found_error() -> None:
    """Test checkIp endpoint error response (NotFoundError) with WireMock"""
    test_id = "anomaly.blocks.check_ip.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.anomaly.blocks.check_ip(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/anomaly/blocks/ips/id", None, 1)


def test_anomaly_blocks_check_ip_throws_too_many_requests_error() -> None:
    """Test checkIp endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "anomaly.blocks.check_ip.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.anomaly.blocks.check_ip(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/anomaly/blocks/ips/id", None, 1)


def test_anomaly_blocks_unblock_ip() -> None:
    """Test unblockIp endpoint with WireMock"""
    test_id = "anomaly.blocks.unblock_ip.0"
    client = get_client(test_id)
    client.anomaly.blocks.unblock_ip(
        id="id",
    )
    verify_request_count(test_id, "DELETE", "/anomaly/blocks/ips/id", None, 1)


def test_anomaly_blocks_unblock_ip_throws_bad_request_error() -> None:
    """Test unblockIp endpoint error response (BadRequestError) with WireMock"""
    test_id = "anomaly.blocks.unblock_ip.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.anomaly.blocks.unblock_ip(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/anomaly/blocks/ips/id", None, 1)


def test_anomaly_blocks_unblock_ip_throws_unauthorized_error() -> None:
    """Test unblockIp endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "anomaly.blocks.unblock_ip.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.anomaly.blocks.unblock_ip(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/anomaly/blocks/ips/id", None, 1)


def test_anomaly_blocks_unblock_ip_throws_forbidden_error() -> None:
    """Test unblockIp endpoint error response (ForbiddenError) with WireMock"""
    test_id = "anomaly.blocks.unblock_ip.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.anomaly.blocks.unblock_ip(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/anomaly/blocks/ips/id", None, 1)


def test_anomaly_blocks_unblock_ip_throws_too_many_requests_error() -> None:
    """Test unblockIp endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "anomaly.blocks.unblock_ip.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.anomaly.blocks.unblock_ip(
            id="id",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/anomaly/blocks/ips/id", None, 1)
