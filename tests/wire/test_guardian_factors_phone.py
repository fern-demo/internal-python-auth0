import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_guardian_factors_phone_get_message_types() -> None:
    """Test getMessageTypes endpoint with WireMock"""
    test_id = "guardian.factors.phone.get_message_types.0"
    client = get_client(test_id)
    client.guardian.factors.phone.get_message_types()
    verify_request_count(test_id, "GET", "/guardian/factors/phone/message-types", None, 1)


def test_guardian_factors_phone_get_message_types_throws_bad_request_error() -> None:
    """Test getMessageTypes endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.phone.get_message_types.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.phone.get_message_types()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/phone/message-types", None, 1)


def test_guardian_factors_phone_get_message_types_throws_unauthorized_error() -> None:
    """Test getMessageTypes endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.phone.get_message_types.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.phone.get_message_types()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/phone/message-types", None, 1)


def test_guardian_factors_phone_get_message_types_throws_forbidden_error() -> None:
    """Test getMessageTypes endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.phone.get_message_types.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.phone.get_message_types()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/phone/message-types", None, 1)


def test_guardian_factors_phone_set_message_types() -> None:
    """Test setMessageTypes endpoint with WireMock"""
    test_id = "guardian.factors.phone.set_message_types.0"
    client = get_client(test_id)
    client.guardian.factors.phone.set_message_types(
        message_types=["sms"],
    )
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/message-types", None, 1)


def test_guardian_factors_phone_set_message_types_throws_bad_request_error() -> None:
    """Test setMessageTypes endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.phone.set_message_types.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.phone.set_message_types(
            message_types=["sms", "sms"],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/message-types", None, 1)


def test_guardian_factors_phone_set_message_types_throws_unauthorized_error() -> None:
    """Test setMessageTypes endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.phone.set_message_types.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.phone.set_message_types(
            message_types=["sms", "sms"],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/message-types", None, 1)


def test_guardian_factors_phone_set_message_types_throws_forbidden_error() -> None:
    """Test setMessageTypes endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.phone.set_message_types.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.phone.set_message_types(
            message_types=["sms", "sms"],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/message-types", None, 1)


def test_guardian_factors_phone_set_message_types_throws_not_found_error() -> None:
    """Test setMessageTypes endpoint error response (NotFoundError) with WireMock"""
    test_id = "guardian.factors.phone.set_message_types.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.guardian.factors.phone.set_message_types(
            message_types=["sms", "sms"],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/message-types", None, 1)


def test_guardian_factors_phone_get_twilio_provider() -> None:
    """Test getTwilioProvider endpoint with WireMock"""
    test_id = "guardian.factors.phone.get_twilio_provider.0"
    client = get_client(test_id)
    client.guardian.factors.phone.get_twilio_provider()
    verify_request_count(test_id, "GET", "/guardian/factors/phone/providers/twilio", None, 1)


def test_guardian_factors_phone_get_twilio_provider_throws_bad_request_error() -> None:
    """Test getTwilioProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.phone.get_twilio_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.phone.get_twilio_provider()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/phone/providers/twilio", None, 1)


def test_guardian_factors_phone_get_twilio_provider_throws_unauthorized_error() -> None:
    """Test getTwilioProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.phone.get_twilio_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.phone.get_twilio_provider()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/phone/providers/twilio", None, 1)


def test_guardian_factors_phone_get_twilio_provider_throws_forbidden_error() -> None:
    """Test getTwilioProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.phone.get_twilio_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.phone.get_twilio_provider()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/phone/providers/twilio", None, 1)


def test_guardian_factors_phone_set_twilio_provider() -> None:
    """Test setTwilioProvider endpoint with WireMock"""
    test_id = "guardian.factors.phone.set_twilio_provider.0"
    client = get_client(test_id)
    client.guardian.factors.phone.set_twilio_provider()
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/providers/twilio", None, 1)


def test_guardian_factors_phone_set_twilio_provider_throws_bad_request_error() -> None:
    """Test setTwilioProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.phone.set_twilio_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.phone.set_twilio_provider()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/providers/twilio", None, 1)


def test_guardian_factors_phone_set_twilio_provider_throws_unauthorized_error() -> None:
    """Test setTwilioProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.phone.set_twilio_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.phone.set_twilio_provider()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/providers/twilio", None, 1)


def test_guardian_factors_phone_set_twilio_provider_throws_forbidden_error() -> None:
    """Test setTwilioProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.phone.set_twilio_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.phone.set_twilio_provider()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/providers/twilio", None, 1)


def test_guardian_factors_phone_get_selected_provider() -> None:
    """Test getSelectedProvider endpoint with WireMock"""
    test_id = "guardian.factors.phone.get_selected_provider.0"
    client = get_client(test_id)
    client.guardian.factors.phone.get_selected_provider()
    verify_request_count(test_id, "GET", "/guardian/factors/phone/selected-provider", None, 1)


def test_guardian_factors_phone_get_selected_provider_throws_bad_request_error() -> None:
    """Test getSelectedProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.phone.get_selected_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.phone.get_selected_provider()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/phone/selected-provider", None, 1)


def test_guardian_factors_phone_get_selected_provider_throws_unauthorized_error() -> None:
    """Test getSelectedProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.phone.get_selected_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.phone.get_selected_provider()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/phone/selected-provider", None, 1)


def test_guardian_factors_phone_get_selected_provider_throws_forbidden_error() -> None:
    """Test getSelectedProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.phone.get_selected_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.phone.get_selected_provider()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/phone/selected-provider", None, 1)


def test_guardian_factors_phone_set_provider() -> None:
    """Test setProvider endpoint with WireMock"""
    test_id = "guardian.factors.phone.set_provider.0"
    client = get_client(test_id)
    client.guardian.factors.phone.set_provider(
        provider="auth0",
    )
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/selected-provider", None, 1)


def test_guardian_factors_phone_set_provider_throws_bad_request_error() -> None:
    """Test setProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.phone.set_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.phone.set_provider(
            provider="auth0",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/selected-provider", None, 1)


def test_guardian_factors_phone_set_provider_throws_unauthorized_error() -> None:
    """Test setProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.phone.set_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.phone.set_provider(
            provider="auth0",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/selected-provider", None, 1)


def test_guardian_factors_phone_set_provider_throws_forbidden_error() -> None:
    """Test setProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.phone.set_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.phone.set_provider(
            provider="auth0",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/selected-provider", None, 1)


def test_guardian_factors_phone_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "guardian.factors.phone.get.0"
    client = get_client(test_id)
    client.guardian.factors.phone.get()
    verify_request_count(test_id, "GET", "/guardian/factors/phone/settings", None, 1)


def test_guardian_factors_phone_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.phone.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.phone.get()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/phone/settings", None, 1)


def test_guardian_factors_phone_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.phone.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.phone.get()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/phone/settings", None, 1)


def test_guardian_factors_phone_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "guardian.factors.phone.get.3"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.guardian.factors.phone.get()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/phone/settings", None, 1)


def test_guardian_factors_phone_set_() -> None:
    """Test set endpoint with WireMock"""
    test_id = "guardian.factors.phone.set_.0"
    client = get_client(test_id)
    client.guardian.factors.phone.set(
        otp_length=1,
        otp_expiration_time=1,
    )
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/settings", None, 1)


def test_guardian_factors_phone_set__throws_bad_request_error() -> None:
    """Test set endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.phone.set_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.phone.set(
            otp_length=10,
            otp_expiration_time=3600,
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/settings", None, 1)


def test_guardian_factors_phone_set__throws_unauthorized_error() -> None:
    """Test set endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.phone.set_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.phone.set(
            otp_length=10,
            otp_expiration_time=3600,
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/settings", None, 1)


def test_guardian_factors_phone_set__throws_forbidden_error() -> None:
    """Test set endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.phone.set_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.phone.set(
            otp_length=10,
            otp_expiration_time=3600,
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/settings", None, 1)


def test_guardian_factors_phone_set__throws_too_many_requests_error() -> None:
    """Test set endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "guardian.factors.phone.set_.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.guardian.factors.phone.set(
            otp_length=10,
            otp_expiration_time=3600,
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/settings", None, 1)


def test_guardian_factors_phone_get_templates() -> None:
    """Test getTemplates endpoint with WireMock"""
    test_id = "guardian.factors.phone.get_templates.0"
    client = get_client(test_id)
    client.guardian.factors.phone.get_templates()
    verify_request_count(test_id, "GET", "/guardian/factors/phone/templates", None, 1)


def test_guardian_factors_phone_get_templates_throws_bad_request_error() -> None:
    """Test getTemplates endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.phone.get_templates.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.phone.get_templates()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/phone/templates", None, 1)


def test_guardian_factors_phone_get_templates_throws_unauthorized_error() -> None:
    """Test getTemplates endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.phone.get_templates.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.phone.get_templates()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/phone/templates", None, 1)


def test_guardian_factors_phone_get_templates_throws_forbidden_error() -> None:
    """Test getTemplates endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.phone.get_templates.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.phone.get_templates()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/phone/templates", None, 1)


def test_guardian_factors_phone_set_templates() -> None:
    """Test setTemplates endpoint with WireMock"""
    test_id = "guardian.factors.phone.set_templates.0"
    client = get_client(test_id)
    client.guardian.factors.phone.set_templates(
        enrollment_message="enrollment_message",
        verification_message="verification_message",
    )
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/templates", None, 1)


def test_guardian_factors_phone_set_templates_throws_bad_request_error() -> None:
    """Test setTemplates endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.phone.set_templates.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.phone.set_templates(
            enrollment_message="{{code}} is your verification code for {{tenant.friendly_name}}. Please enter this code to verify your enrollment.",
            verification_message="{{code}} is your verification code for {{tenant.friendly_name}}",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/templates", None, 1)


def test_guardian_factors_phone_set_templates_throws_unauthorized_error() -> None:
    """Test setTemplates endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.phone.set_templates.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.phone.set_templates(
            enrollment_message="{{code}} is your verification code for {{tenant.friendly_name}}. Please enter this code to verify your enrollment.",
            verification_message="{{code}} is your verification code for {{tenant.friendly_name}}",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/templates", None, 1)


def test_guardian_factors_phone_set_templates_throws_forbidden_error() -> None:
    """Test setTemplates endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.phone.set_templates.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.phone.set_templates(
            enrollment_message="{{code}} is your verification code for {{tenant.friendly_name}}. Please enter this code to verify your enrollment.",
            verification_message="{{code}} is your verification code for {{tenant.friendly_name}}",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/phone/templates", None, 1)
