import pytest
from .conftest import get_client, verify_request_count

from auth0.management import BadRequestError, ForbiddenError, UnauthorizedError
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_guardian_factors_pushNotification_get_apns_provider() -> None:
    """Test getApnsProvider endpoint with WireMock"""
    test_id = "guardian.factors.push_notification.get_apns_provider.0"
    client = get_client(test_id)
    client.guardian.factors.push_notification.get_apns_provider()
    verify_request_count(test_id, "GET", "/guardian/factors/push-notification/providers/apns", None, 1)


def test_guardian_factors_pushNotification_get_apns_provider_throws_bad_request_error() -> None:
    """Test getApnsProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.push_notification.get_apns_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.push_notification.get_apns_provider()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/push-notification/providers/apns", None, 1)


def test_guardian_factors_pushNotification_get_apns_provider_throws_unauthorized_error() -> None:
    """Test getApnsProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.push_notification.get_apns_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.push_notification.get_apns_provider()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/push-notification/providers/apns", None, 1)


def test_guardian_factors_pushNotification_get_apns_provider_throws_forbidden_error() -> None:
    """Test getApnsProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.push_notification.get_apns_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.push_notification.get_apns_provider()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/push-notification/providers/apns", None, 1)


def test_guardian_factors_pushNotification_set_apns_provider() -> None:
    """Test setApnsProvider endpoint with WireMock"""
    test_id = "guardian.factors.push_notification.set_apns_provider.0"
    client = get_client(test_id)
    client.guardian.factors.push_notification.set_apns_provider()
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/providers/apns", None, 1)


def test_guardian_factors_pushNotification_set_apns_provider_throws_bad_request_error() -> None:
    """Test setApnsProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.push_notification.set_apns_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.push_notification.set_apns_provider()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/providers/apns", None, 1)


def test_guardian_factors_pushNotification_set_apns_provider_throws_unauthorized_error() -> None:
    """Test setApnsProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.push_notification.set_apns_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.push_notification.set_apns_provider()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/providers/apns", None, 1)


def test_guardian_factors_pushNotification_set_apns_provider_throws_forbidden_error() -> None:
    """Test setApnsProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.push_notification.set_apns_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.push_notification.set_apns_provider()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/providers/apns", None, 1)


def test_guardian_factors_pushNotification_update_apns_provider() -> None:
    """Test updateApnsProvider endpoint with WireMock"""
    test_id = "guardian.factors.push_notification.update_apns_provider.0"
    client = get_client(test_id)
    client.guardian.factors.push_notification.update_apns_provider()
    verify_request_count(test_id, "PATCH", "/guardian/factors/push-notification/providers/apns", None, 1)


def test_guardian_factors_pushNotification_update_apns_provider_throws_bad_request_error() -> None:
    """Test updateApnsProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.push_notification.update_apns_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.push_notification.update_apns_provider()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/guardian/factors/push-notification/providers/apns", None, 1)


def test_guardian_factors_pushNotification_update_apns_provider_throws_unauthorized_error() -> None:
    """Test updateApnsProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.push_notification.update_apns_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.push_notification.update_apns_provider()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/guardian/factors/push-notification/providers/apns", None, 1)


def test_guardian_factors_pushNotification_update_apns_provider_throws_forbidden_error() -> None:
    """Test updateApnsProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.push_notification.update_apns_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.push_notification.update_apns_provider()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/guardian/factors/push-notification/providers/apns", None, 1)


def test_guardian_factors_pushNotification_set_fcm_provider() -> None:
    """Test setFcmProvider endpoint with WireMock"""
    test_id = "guardian.factors.push_notification.set_fcm_provider.0"
    client = get_client(test_id)
    client.guardian.factors.push_notification.set_fcm_provider()
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/providers/fcm", None, 1)


def test_guardian_factors_pushNotification_set_fcm_provider_throws_bad_request_error() -> None:
    """Test setFcmProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.push_notification.set_fcm_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.push_notification.set_fcm_provider()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/providers/fcm", None, 1)


def test_guardian_factors_pushNotification_set_fcm_provider_throws_unauthorized_error() -> None:
    """Test setFcmProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.push_notification.set_fcm_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.push_notification.set_fcm_provider()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/providers/fcm", None, 1)


def test_guardian_factors_pushNotification_set_fcm_provider_throws_forbidden_error() -> None:
    """Test setFcmProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.push_notification.set_fcm_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.push_notification.set_fcm_provider()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/providers/fcm", None, 1)


def test_guardian_factors_pushNotification_update_fcm_provider() -> None:
    """Test updateFcmProvider endpoint with WireMock"""
    test_id = "guardian.factors.push_notification.update_fcm_provider.0"
    client = get_client(test_id)
    client.guardian.factors.push_notification.update_fcm_provider()
    verify_request_count(test_id, "PATCH", "/guardian/factors/push-notification/providers/fcm", None, 1)


def test_guardian_factors_pushNotification_update_fcm_provider_throws_bad_request_error() -> None:
    """Test updateFcmProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.push_notification.update_fcm_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.push_notification.update_fcm_provider()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/guardian/factors/push-notification/providers/fcm", None, 1)


def test_guardian_factors_pushNotification_update_fcm_provider_throws_unauthorized_error() -> None:
    """Test updateFcmProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.push_notification.update_fcm_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.push_notification.update_fcm_provider()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/guardian/factors/push-notification/providers/fcm", None, 1)


def test_guardian_factors_pushNotification_update_fcm_provider_throws_forbidden_error() -> None:
    """Test updateFcmProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.push_notification.update_fcm_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.push_notification.update_fcm_provider()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/guardian/factors/push-notification/providers/fcm", None, 1)


def test_guardian_factors_pushNotification_set_fcmv_1_provider() -> None:
    """Test setFcmv1Provider endpoint with WireMock"""
    test_id = "guardian.factors.push_notification.set_fcmv_1_provider.0"
    client = get_client(test_id)
    client.guardian.factors.push_notification.set_fcmv_1_provider()
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/providers/fcmv1", None, 1)


def test_guardian_factors_pushNotification_set_fcmv_1_provider_throws_bad_request_error() -> None:
    """Test setFcmv1Provider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.push_notification.set_fcmv_1_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.push_notification.set_fcmv_1_provider()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/providers/fcmv1", None, 1)


def test_guardian_factors_pushNotification_set_fcmv_1_provider_throws_unauthorized_error() -> None:
    """Test setFcmv1Provider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.push_notification.set_fcmv_1_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.push_notification.set_fcmv_1_provider()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/providers/fcmv1", None, 1)


def test_guardian_factors_pushNotification_set_fcmv_1_provider_throws_forbidden_error() -> None:
    """Test setFcmv1Provider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.push_notification.set_fcmv_1_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.push_notification.set_fcmv_1_provider()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/providers/fcmv1", None, 1)


def test_guardian_factors_pushNotification_update_fcmv_1_provider() -> None:
    """Test updateFcmv1Provider endpoint with WireMock"""
    test_id = "guardian.factors.push_notification.update_fcmv_1_provider.0"
    client = get_client(test_id)
    client.guardian.factors.push_notification.update_fcmv_1_provider()
    verify_request_count(test_id, "PATCH", "/guardian/factors/push-notification/providers/fcmv1", None, 1)


def test_guardian_factors_pushNotification_update_fcmv_1_provider_throws_bad_request_error() -> None:
    """Test updateFcmv1Provider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.push_notification.update_fcmv_1_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.push_notification.update_fcmv_1_provider()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/guardian/factors/push-notification/providers/fcmv1", None, 1)


def test_guardian_factors_pushNotification_update_fcmv_1_provider_throws_unauthorized_error() -> None:
    """Test updateFcmv1Provider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.push_notification.update_fcmv_1_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.push_notification.update_fcmv_1_provider()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/guardian/factors/push-notification/providers/fcmv1", None, 1)


def test_guardian_factors_pushNotification_update_fcmv_1_provider_throws_forbidden_error() -> None:
    """Test updateFcmv1Provider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.push_notification.update_fcmv_1_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.push_notification.update_fcmv_1_provider()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/guardian/factors/push-notification/providers/fcmv1", None, 1)


def test_guardian_factors_pushNotification_get_sns_provider() -> None:
    """Test getSnsProvider endpoint with WireMock"""
    test_id = "guardian.factors.push_notification.get_sns_provider.0"
    client = get_client(test_id)
    client.guardian.factors.push_notification.get_sns_provider()
    verify_request_count(test_id, "GET", "/guardian/factors/push-notification/providers/sns", None, 1)


def test_guardian_factors_pushNotification_get_sns_provider_throws_bad_request_error() -> None:
    """Test getSnsProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.push_notification.get_sns_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.push_notification.get_sns_provider()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/push-notification/providers/sns", None, 1)


def test_guardian_factors_pushNotification_get_sns_provider_throws_unauthorized_error() -> None:
    """Test getSnsProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.push_notification.get_sns_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.push_notification.get_sns_provider()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/push-notification/providers/sns", None, 1)


def test_guardian_factors_pushNotification_get_sns_provider_throws_forbidden_error() -> None:
    """Test getSnsProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.push_notification.get_sns_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.push_notification.get_sns_provider()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/push-notification/providers/sns", None, 1)


def test_guardian_factors_pushNotification_set_sns_provider() -> None:
    """Test setSnsProvider endpoint with WireMock"""
    test_id = "guardian.factors.push_notification.set_sns_provider.0"
    client = get_client(test_id)
    client.guardian.factors.push_notification.set_sns_provider()
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/providers/sns", None, 1)


def test_guardian_factors_pushNotification_set_sns_provider_throws_bad_request_error() -> None:
    """Test setSnsProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.push_notification.set_sns_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.push_notification.set_sns_provider()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/providers/sns", None, 1)


def test_guardian_factors_pushNotification_set_sns_provider_throws_unauthorized_error() -> None:
    """Test setSnsProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.push_notification.set_sns_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.push_notification.set_sns_provider()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/providers/sns", None, 1)


def test_guardian_factors_pushNotification_set_sns_provider_throws_forbidden_error() -> None:
    """Test setSnsProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.push_notification.set_sns_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.push_notification.set_sns_provider()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/providers/sns", None, 1)


def test_guardian_factors_pushNotification_update_sns_provider() -> None:
    """Test updateSnsProvider endpoint with WireMock"""
    test_id = "guardian.factors.push_notification.update_sns_provider.0"
    client = get_client(test_id)
    client.guardian.factors.push_notification.update_sns_provider()
    verify_request_count(test_id, "PATCH", "/guardian/factors/push-notification/providers/sns", None, 1)


def test_guardian_factors_pushNotification_update_sns_provider_throws_bad_request_error() -> None:
    """Test updateSnsProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.push_notification.update_sns_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.push_notification.update_sns_provider()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/guardian/factors/push-notification/providers/sns", None, 1)


def test_guardian_factors_pushNotification_update_sns_provider_throws_unauthorized_error() -> None:
    """Test updateSnsProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.push_notification.update_sns_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.push_notification.update_sns_provider()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/guardian/factors/push-notification/providers/sns", None, 1)


def test_guardian_factors_pushNotification_update_sns_provider_throws_forbidden_error() -> None:
    """Test updateSnsProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.push_notification.update_sns_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.push_notification.update_sns_provider()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/guardian/factors/push-notification/providers/sns", None, 1)


def test_guardian_factors_pushNotification_get_selected_provider() -> None:
    """Test getSelectedProvider endpoint with WireMock"""
    test_id = "guardian.factors.push_notification.get_selected_provider.0"
    client = get_client(test_id)
    client.guardian.factors.push_notification.get_selected_provider()
    verify_request_count(test_id, "GET", "/guardian/factors/push-notification/selected-provider", None, 1)


def test_guardian_factors_pushNotification_get_selected_provider_throws_bad_request_error() -> None:
    """Test getSelectedProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.push_notification.get_selected_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.push_notification.get_selected_provider()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/push-notification/selected-provider", None, 1)


def test_guardian_factors_pushNotification_get_selected_provider_throws_unauthorized_error() -> None:
    """Test getSelectedProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.push_notification.get_selected_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.push_notification.get_selected_provider()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/push-notification/selected-provider", None, 1)


def test_guardian_factors_pushNotification_get_selected_provider_throws_forbidden_error() -> None:
    """Test getSelectedProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.push_notification.get_selected_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.push_notification.get_selected_provider()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/guardian/factors/push-notification/selected-provider", None, 1)


def test_guardian_factors_pushNotification_set_provider() -> None:
    """Test setProvider endpoint with WireMock"""
    test_id = "guardian.factors.push_notification.set_provider.0"
    client = get_client(test_id)
    client.guardian.factors.push_notification.set_provider(
        provider="guardian",
    )
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/selected-provider", None, 1)


def test_guardian_factors_pushNotification_set_provider_throws_bad_request_error() -> None:
    """Test setProvider endpoint error response (BadRequestError) with WireMock"""
    test_id = "guardian.factors.push_notification.set_provider.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.guardian.factors.push_notification.set_provider(
            provider="guardian",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/selected-provider", None, 1)


def test_guardian_factors_pushNotification_set_provider_throws_unauthorized_error() -> None:
    """Test setProvider endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "guardian.factors.push_notification.set_provider.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.guardian.factors.push_notification.set_provider(
            provider="guardian",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/selected-provider", None, 1)


def test_guardian_factors_pushNotification_set_provider_throws_forbidden_error() -> None:
    """Test setProvider endpoint error response (ForbiddenError) with WireMock"""
    test_id = "guardian.factors.push_notification.set_provider.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.guardian.factors.push_notification.set_provider(
            provider="guardian",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/guardian/factors/push-notification/selected-provider", None, 1)
