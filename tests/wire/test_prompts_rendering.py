import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    AculConfigsItem,
    BadRequestError,
    ForbiddenError,
    NotFoundError,
    PaymentRequiredError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_prompts_rendering_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "prompts.rendering.list_.0"
    client = get_client(test_id)
    client.prompts.rendering.list(
        fields="fields",
        include_fields=True,
        page=1,
        per_page=1,
        include_totals=True,
        prompt="prompt",
        screen="screen",
        rendering_mode="advanced",
    )
    verify_request_count(
        test_id,
        "GET",
        "/prompts/rendering",
        {
            "fields": "fields",
            "include_fields": "true",
            "page": "1",
            "per_page": "1",
            "include_totals": "true",
            "prompt": "prompt",
            "screen": "screen",
            "rendering_mode": "advanced",
        },
        1,
    )


def test_prompts_rendering_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "prompts.rendering.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.prompts.rendering.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts/rendering", None, 1)


def test_prompts_rendering_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "prompts.rendering.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.prompts.rendering.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts/rendering", None, 1)


def test_prompts_rendering_list__throws_payment_required_error() -> None:
    """Test list endpoint error response (PaymentRequiredError) with WireMock"""
    test_id = "prompts.rendering.list_.3"
    client = get_client(test_id)
    with pytest.raises(PaymentRequiredError) as exc_info:
        client.prompts.rendering.list()
    assert exc_info.value.status_code == 402
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts/rendering", None, 1)


def test_prompts_rendering_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "prompts.rendering.list_.4"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.prompts.rendering.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts/rendering", None, 1)


def test_prompts_rendering_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "prompts.rendering.list_.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.prompts.rendering.list()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts/rendering", None, 1)


def test_prompts_rendering_bulk_update() -> None:
    """Test bulkUpdate endpoint with WireMock"""
    test_id = "prompts.rendering.bulk_update.0"
    client = get_client(test_id)
    client.prompts.rendering.bulk_update(
        configs=[
            AculConfigsItem(
                prompt="login",
                screen="login",
            )
        ],
    )
    verify_request_count(test_id, "PATCH", "/prompts/rendering", None, 1)


def test_prompts_rendering_bulk_update_throws_bad_request_error() -> None:
    """Test bulkUpdate endpoint error response (BadRequestError) with WireMock"""
    test_id = "prompts.rendering.bulk_update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.prompts.rendering.bulk_update(
            configs=[
                AculConfigsItem(
                    prompt="login",
                    screen="login",
                ),
                AculConfigsItem(
                    prompt="login",
                    screen="login",
                ),
            ],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/prompts/rendering", None, 1)


def test_prompts_rendering_bulk_update_throws_unauthorized_error() -> None:
    """Test bulkUpdate endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "prompts.rendering.bulk_update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.prompts.rendering.bulk_update(
            configs=[
                AculConfigsItem(
                    prompt="login",
                    screen="login",
                ),
                AculConfigsItem(
                    prompt="login",
                    screen="login",
                ),
            ],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/prompts/rendering", None, 1)


def test_prompts_rendering_bulk_update_throws_payment_required_error() -> None:
    """Test bulkUpdate endpoint error response (PaymentRequiredError) with WireMock"""
    test_id = "prompts.rendering.bulk_update.3"
    client = get_client(test_id)
    with pytest.raises(PaymentRequiredError) as exc_info:
        client.prompts.rendering.bulk_update(
            configs=[
                AculConfigsItem(
                    prompt="login",
                    screen="login",
                ),
                AculConfigsItem(
                    prompt="login",
                    screen="login",
                ),
            ],
        )
    assert exc_info.value.status_code == 402
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/prompts/rendering", None, 1)


def test_prompts_rendering_bulk_update_throws_forbidden_error() -> None:
    """Test bulkUpdate endpoint error response (ForbiddenError) with WireMock"""
    test_id = "prompts.rendering.bulk_update.4"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.prompts.rendering.bulk_update(
            configs=[
                AculConfigsItem(
                    prompt="login",
                    screen="login",
                ),
                AculConfigsItem(
                    prompt="login",
                    screen="login",
                ),
            ],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/prompts/rendering", None, 1)


def test_prompts_rendering_bulk_update_throws_too_many_requests_error() -> None:
    """Test bulkUpdate endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "prompts.rendering.bulk_update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.prompts.rendering.bulk_update(
            configs=[
                AculConfigsItem(
                    prompt="login",
                    screen="login",
                ),
                AculConfigsItem(
                    prompt="login",
                    screen="login",
                ),
            ],
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/prompts/rendering", None, 1)


def test_prompts_rendering_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "prompts.rendering.get.0"
    client = get_client(test_id)
    client.prompts.rendering.get(
        prompt="login",
        screen="login",
    )
    verify_request_count(test_id, "GET", "/prompts/login/screen/login/rendering", None, 1)


def test_prompts_rendering_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "prompts.rendering.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.prompts.rendering.get(
            prompt="login",
            screen="login",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts/login/screen/login/rendering", None, 1)


def test_prompts_rendering_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "prompts.rendering.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.prompts.rendering.get(
            prompt="login",
            screen="login",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts/login/screen/login/rendering", None, 1)


def test_prompts_rendering_get_throws_payment_required_error() -> None:
    """Test get endpoint error response (PaymentRequiredError) with WireMock"""
    test_id = "prompts.rendering.get.3"
    client = get_client(test_id)
    with pytest.raises(PaymentRequiredError) as exc_info:
        client.prompts.rendering.get(
            prompt="login",
            screen="login",
        )
    assert exc_info.value.status_code == 402
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts/login/screen/login/rendering", None, 1)


def test_prompts_rendering_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "prompts.rendering.get.4"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.prompts.rendering.get(
            prompt="login",
            screen="login",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts/login/screen/login/rendering", None, 1)


def test_prompts_rendering_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "prompts.rendering.get.5"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.prompts.rendering.get(
            prompt="login",
            screen="login",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts/login/screen/login/rendering", None, 1)


def test_prompts_rendering_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "prompts.rendering.get.6"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.prompts.rendering.get(
            prompt="login",
            screen="login",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/prompts/login/screen/login/rendering", None, 1)


def test_prompts_rendering_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "prompts.rendering.update.0"
    client = get_client(test_id)
    client.prompts.rendering.update(
        prompt="login",
        screen="login",
    )
    verify_request_count(test_id, "PATCH", "/prompts/login/screen/login/rendering", None, 1)


def test_prompts_rendering_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "prompts.rendering.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.prompts.rendering.update(
            prompt="login",
            screen="login",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/prompts/login/screen/login/rendering", None, 1)


def test_prompts_rendering_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "prompts.rendering.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.prompts.rendering.update(
            prompt="login",
            screen="login",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/prompts/login/screen/login/rendering", None, 1)


def test_prompts_rendering_update_throws_payment_required_error() -> None:
    """Test update endpoint error response (PaymentRequiredError) with WireMock"""
    test_id = "prompts.rendering.update.3"
    client = get_client(test_id)
    with pytest.raises(PaymentRequiredError) as exc_info:
        client.prompts.rendering.update(
            prompt="login",
            screen="login",
        )
    assert exc_info.value.status_code == 402
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/prompts/login/screen/login/rendering", None, 1)


def test_prompts_rendering_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "prompts.rendering.update.4"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.prompts.rendering.update(
            prompt="login",
            screen="login",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/prompts/login/screen/login/rendering", None, 1)


def test_prompts_rendering_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "prompts.rendering.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.prompts.rendering.update(
            prompt="login",
            screen="login",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/prompts/login/screen/login/rendering", None, 1)
