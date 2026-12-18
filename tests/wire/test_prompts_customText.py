import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_prompts_customText_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "prompts.custom_text.get.0"
    client = get_client(test_id)
    client.prompts.custom_text.get(
        prompt="login",
        language="am",
    )
    verify_request_count(test_id, "GET", "/prompts/login/custom-text/am", None, 1)


def test_prompts_customText_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "prompts.custom_text.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.prompts.custom_text.get(
            prompt="login",
            language="am",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts/login/custom-text/am", None, 1)


def test_prompts_customText_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "prompts.custom_text.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.prompts.custom_text.get(
            prompt="login",
            language="am",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts/login/custom-text/am", None, 1)


def test_prompts_customText_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "prompts.custom_text.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.prompts.custom_text.get(
            prompt="login",
            language="am",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts/login/custom-text/am", None, 1)


def test_prompts_customText_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "prompts.custom_text.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.prompts.custom_text.get(
            prompt="login",
            language="am",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts/login/custom-text/am", None, 1)


def test_prompts_customText_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "prompts.custom_text.get.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.prompts.custom_text.get(
            prompt="login",
            language="am",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts/login/custom-text/am", None, 1)


def test_prompts_customText_set_() -> None:
    """Test set endpoint with WireMock"""
    test_id = "prompts.custom_text.set_.0"
    client = get_client(test_id)
    client.prompts.custom_text.set(
        prompt="login",
        language="am",
        request={"key": "value"},
    )
    verify_request_count(test_id, "PUT", "/prompts/login/custom-text/am", None, 1)


def test_prompts_customText_set__throws_bad_request_error() -> None:
    """Test set endpoint error response (BadRequestError) with WireMock"""
    test_id = "prompts.custom_text.set_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.prompts.custom_text.set(
            prompt="login",
            language="am",
            request={"string": {"key": "value"}},
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/prompts/login/custom-text/am", None, 1)


def test_prompts_customText_set__throws_unauthorized_error() -> None:
    """Test set endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "prompts.custom_text.set_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.prompts.custom_text.set(
            prompt="login",
            language="am",
            request={"string": {"key": "value"}},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/prompts/login/custom-text/am", None, 1)


def test_prompts_customText_set__throws_forbidden_error() -> None:
    """Test set endpoint error response (ForbiddenError) with WireMock"""
    test_id = "prompts.custom_text.set_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.prompts.custom_text.set(
            prompt="login",
            language="am",
            request={"string": {"key": "value"}},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/prompts/login/custom-text/am", None, 1)


def test_prompts_customText_set__throws_too_many_requests_error() -> None:
    """Test set endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "prompts.custom_text.set_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.prompts.custom_text.set(
            prompt="login",
            language="am",
            request={"string": {"key": "value"}},
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/prompts/login/custom-text/am", None, 1)
