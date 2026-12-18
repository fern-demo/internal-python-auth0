import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_guardian_factors_sms_get_twilio_provider() -> None:
    """Test getTwilioProvider endpoint with WireMock"""
    test_id = "guardian.factors.sms.get_twilio_provider.0"
    client = get_client(test_id)
    client.guardian.factors.sms.get_twilio_provider()
    verify_request_count(test_id, "GET", "/guardian/factors/sms/providers/twilio", None, 1)


def test_guardian_factors_sms_get_twilio_provider_throws_bad_request_error() -> None:
    """Test getTwilioProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.sms.get_twilio_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.sms.get_twilio_provider()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/sms/providers/twilio", None, 1)


def test_guardian_factors_sms_get_twilio_provider_throws_unauthorized_error() -> None:
    """Test getTwilioProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.sms.get_twilio_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.sms.get_twilio_provider()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/sms/providers/twilio", None, 1)


def test_guardian_factors_sms_get_twilio_provider_throws_forbidden_error() -> None:
    """Test getTwilioProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.sms.get_twilio_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.sms.get_twilio_provider()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/sms/providers/twilio", None, 1)


def test_guardian_factors_sms_set_twilio_provider() -> None:
    """Test setTwilioProvider endpoint with WireMock"""
    test_id = "guardian.factors.sms.set_twilio_provider.0"
    client = get_client(test_id)
    client.guardian.factors.sms.set_twilio_provider()
    verify_request_count(test_id, "PUT", "/guardian/factors/sms/providers/twilio", None, 1)


def test_guardian_factors_sms_set_twilio_provider_throws_bad_request_error() -> None:
    """Test setTwilioProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.sms.set_twilio_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.sms.set_twilio_provider()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/sms/providers/twilio", None, 1)


def test_guardian_factors_sms_set_twilio_provider_throws_unauthorized_error() -> None:
    """Test setTwilioProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.sms.set_twilio_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.sms.set_twilio_provider()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/sms/providers/twilio", None, 1)


def test_guardian_factors_sms_set_twilio_provider_throws_forbidden_error() -> None:
    """Test setTwilioProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.sms.set_twilio_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.sms.set_twilio_provider()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/sms/providers/twilio", None, 1)


def test_guardian_factors_sms_get_selected_provider() -> None:
    """Test getSelectedProvider endpoint with WireMock"""
    test_id = "guardian.factors.sms.get_selected_provider.0"
    client = get_client(test_id)
    client.guardian.factors.sms.get_selected_provider()
    verify_request_count(test_id, "GET", "/guardian/factors/sms/selected-provider", None, 1)


def test_guardian_factors_sms_get_selected_provider_throws_bad_request_error() -> None:
    """Test getSelectedProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.sms.get_selected_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.sms.get_selected_provider()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/sms/selected-provider", None, 1)


def test_guardian_factors_sms_get_selected_provider_throws_unauthorized_error() -> None:
    """Test getSelectedProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.sms.get_selected_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.sms.get_selected_provider()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/sms/selected-provider", None, 1)


def test_guardian_factors_sms_get_selected_provider_throws_forbidden_error() -> None:
    """Test getSelectedProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.sms.get_selected_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.sms.get_selected_provider()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/sms/selected-provider", None, 1)


def test_guardian_factors_sms_set_provider() -> None:
    """Test setProvider endpoint with WireMock"""
    test_id = "guardian.factors.sms.set_provider.0"
    client = get_client(test_id)
    client.guardian.factors.sms.set_provider(
        provider="auth0",
    )
    verify_request_count(test_id, "PUT", "/guardian/factors/sms/selected-provider", None, 1)


def test_guardian_factors_sms_set_provider_throws_bad_request_error() -> None:
    """Test setProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.sms.set_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.sms.set_provider(
            provider="auth0",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/sms/selected-provider", None, 1)


def test_guardian_factors_sms_set_provider_throws_unauthorized_error() -> None:
    """Test setProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.sms.set_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.sms.set_provider(
            provider="auth0",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/sms/selected-provider", None, 1)


def test_guardian_factors_sms_set_provider_throws_forbidden_error() -> None:
    """Test setProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.sms.set_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.sms.set_provider(
            provider="auth0",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/sms/selected-provider", None, 1)


def test_guardian_factors_sms_get_templates() -> None:
    """Test getTemplates endpoint with WireMock"""
    test_id = "guardian.factors.sms.get_templates.0"
    client = get_client(test_id)
    client.guardian.factors.sms.get_templates()
    verify_request_count(test_id, "GET", "/guardian/factors/sms/templates", None, 1)


def test_guardian_factors_sms_get_templates_throws_bad_request_error() -> None:
    """Test getTemplates endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.sms.get_templates.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.sms.get_templates()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/sms/templates", None, 1)


def test_guardian_factors_sms_get_templates_throws_unauthorized_error() -> None:
    """Test getTemplates endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.sms.get_templates.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.sms.get_templates()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/sms/templates", None, 1)


def test_guardian_factors_sms_get_templates_throws_forbidden_error() -> None:
    """Test getTemplates endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.sms.get_templates.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.sms.get_templates()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/sms/templates", None, 1)


def test_guardian_factors_sms_set_templates() -> None:
    """Test setTemplates endpoint with WireMock"""
    test_id = "guardian.factors.sms.set_templates.0"
    client = get_client(test_id)
    client.guardian.factors.sms.set_templates(
        enrollment_message="enrollment_message",
        verification_message="verification_message",
    )
    verify_request_count(test_id, "PUT", "/guardian/factors/sms/templates", None, 1)


def test_guardian_factors_sms_set_templates_throws_bad_request_error() -> None:
    """Test setTemplates endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.sms.set_templates.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.sms.set_templates(
            enrollment_message="{{code}} is your verification code for {{tenant.friendly_name}}. Please enter this code to verify your enrollment.",
            verification_message="{{code}} is your verification code for {{tenant.friendly_name}}",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/sms/templates", None, 1)


def test_guardian_factors_sms_set_templates_throws_unauthorized_error() -> None:
    """Test setTemplates endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.sms.set_templates.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.sms.set_templates(
            enrollment_message="{{code}} is your verification code for {{tenant.friendly_name}}. Please enter this code to verify your enrollment.",
            verification_message="{{code}} is your verification code for {{tenant.friendly_name}}",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/sms/templates", None, 1)


def test_guardian_factors_sms_set_templates_throws_forbidden_error() -> None:
    """Test setTemplates endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.sms.set_templates.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.sms.set_templates(
            enrollment_message="{{code}} is your verification code for {{tenant.friendly_name}}. Please enter this code to verify your enrollment.",
            verification_message="{{code}} is your verification code for {{tenant.friendly_name}}",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/sms/templates", None, 1)
