import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_stats_get_active_users_count() -> None:
    """Test getActiveUsersCount endpoint with WireMock"""
    test_id = "stats.get_active_users_count.0"
    client = get_client(test_id)
    client.stats.get_active_users_count()
    verify_request_count(test_id, "GET", "/stats/active-users", None, 1)


def test_stats_get_active_users_count_throws_unauthorized_error() -> None:
    """Test getActiveUsersCount endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "stats.get_active_users_count.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.stats.get_active_users_count()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/stats/active-users", None, 1)


def test_stats_get_active_users_count_throws_forbidden_error() -> None:
    """Test getActiveUsersCount endpoint error response (ForbiddenError) with WireMock"""
    test_id = "stats.get_active_users_count.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.stats.get_active_users_count()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/stats/active-users", None, 1)


def test_stats_get_active_users_count_throws_too_many_requests_error() -> None:
    """Test getActiveUsersCount endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "stats.get_active_users_count.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.stats.get_active_users_count()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/stats/active-users", None, 1)


def test_stats_get_daily() -> None:
    """Test getDaily endpoint with WireMock"""
    test_id = "stats.get_daily.0"
    client = get_client(test_id)
    client.stats.get_daily(
        from_="from",
        to="to",
    )
    verify_request_count(test_id, "GET", "/stats/daily", {"from": "from", "to": "to"}, 1)


def test_stats_get_daily_throws_bad_request_error() -> None:
    """Test getDaily endpoint error response (BadRequestError) with WireMock"""
    test_id = "stats.get_daily.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.stats.get_daily()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/stats/daily", None, 1)


def test_stats_get_daily_throws_unauthorized_error() -> None:
    """Test getDaily endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "stats.get_daily.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.stats.get_daily()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/stats/daily", None, 1)


def test_stats_get_daily_throws_forbidden_error() -> None:
    """Test getDaily endpoint error response (ForbiddenError) with WireMock"""
    test_id = "stats.get_daily.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.stats.get_daily()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/stats/daily", None, 1)


def test_stats_get_daily_throws_too_many_requests_error() -> None:
    """Test getDaily endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "stats.get_daily.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.stats.get_daily()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/stats/daily", None, 1)
