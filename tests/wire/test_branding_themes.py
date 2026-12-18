import pytest
from .conftest import get_client, verify_request_count

from auth0.management import (
    BadRequestError,
    BrandingThemeBorders,
    BrandingThemeColors,
    BrandingThemeFontBodyText,
    BrandingThemeFontButtonsText,
    BrandingThemeFontInputLabels,
    BrandingThemeFontLinks,
    BrandingThemeFonts,
    BrandingThemeFontSubtitle,
    BrandingThemeFontTitle,
    BrandingThemePageBackground,
    BrandingThemeWidget,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    TooManyRequestsError,
    UnauthorizedError,
)
from auth0.management.core.jsonable_encoder import jsonable_encoder


def test_branding_themes_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "branding.themes.create.0"
    client = get_client(test_id)
    client.branding.themes.create(
        borders=BrandingThemeBorders(
            button_border_radius=1.1,
            button_border_weight=1.1,
            buttons_style="pill",
            input_border_radius=1.1,
            input_border_weight=1.1,
            inputs_style="pill",
            show_widget_shadow=True,
            widget_border_weight=1.1,
            widget_corner_radius=1.1,
        ),
        colors=BrandingThemeColors(
            body_text="body_text",
            error="error",
            header="header",
            icons="icons",
            input_background="input_background",
            input_border="input_border",
            input_filled_text="input_filled_text",
            input_labels_placeholders="input_labels_placeholders",
            links_focused_components="links_focused_components",
            primary_button="primary_button",
            primary_button_label="primary_button_label",
            secondary_button_border="secondary_button_border",
            secondary_button_label="secondary_button_label",
            success="success",
            widget_background="widget_background",
            widget_border="widget_border",
        ),
        fonts=BrandingThemeFonts(
            body_text=BrandingThemeFontBodyText(
                bold=True,
                size=1.1,
            ),
            buttons_text=BrandingThemeFontButtonsText(
                bold=True,
                size=1.1,
            ),
            font_url="font_url",
            input_labels=BrandingThemeFontInputLabels(
                bold=True,
                size=1.1,
            ),
            links=BrandingThemeFontLinks(
                bold=True,
                size=1.1,
            ),
            links_style="normal",
            reference_text_size=1.1,
            subtitle=BrandingThemeFontSubtitle(
                bold=True,
                size=1.1,
            ),
            title=BrandingThemeFontTitle(
                bold=True,
                size=1.1,
            ),
        ),
        page_background=BrandingThemePageBackground(
            background_color="background_color",
            background_image_url="background_image_url",
            page_layout="center",
        ),
        widget=BrandingThemeWidget(
            header_text_alignment="center",
            logo_height=1.1,
            logo_position="center",
            logo_url="logo_url",
            social_buttons_layout="bottom",
        ),
    )
    verify_request_count(test_id, "POST", "/branding/themes", None, 1)


def test_branding_themes_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "branding.themes.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.branding.themes.create(
            borders=BrandingThemeBorders(
                button_border_radius=10,
                button_border_weight=10,
                buttons_style="pill",
                input_border_radius=10,
                input_border_weight=3,
                inputs_style="pill",
                show_widget_shadow=True,
                widget_border_weight=10,
                widget_corner_radius=50,
            ),
            colors=BrandingThemeColors(
                body_text="body_text",
                error="error",
                header="header",
                icons="icons",
                input_background="input_background",
                input_border="input_border",
                input_filled_text="input_filled_text",
                input_labels_placeholders="input_labels_placeholders",
                links_focused_components="links_focused_components",
                primary_button="primary_button",
                primary_button_label="primary_button_label",
                secondary_button_border="secondary_button_border",
                secondary_button_label="secondary_button_label",
                success="success",
                widget_background="widget_background",
                widget_border="widget_border",
            ),
            fonts=BrandingThemeFonts(
                body_text=BrandingThemeFontBodyText(
                    bold=True,
                    size=150,
                ),
                buttons_text=BrandingThemeFontButtonsText(
                    bold=True,
                    size=150,
                ),
                font_url="font_url",
                input_labels=BrandingThemeFontInputLabels(
                    bold=True,
                    size=150,
                ),
                links=BrandingThemeFontLinks(
                    bold=True,
                    size=150,
                ),
                links_style="normal",
                reference_text_size=24,
                subtitle=BrandingThemeFontSubtitle(
                    bold=True,
                    size=150,
                ),
                title=BrandingThemeFontTitle(
                    bold=True,
                    size=150,
                ),
            ),
            page_background=BrandingThemePageBackground(
                background_color="background_color",
                background_image_url="background_image_url",
                page_layout="center",
            ),
            widget=BrandingThemeWidget(
                header_text_alignment="center",
                logo_height=100,
                logo_position="center",
                logo_url="logo_url",
                social_buttons_layout="bottom",
            ),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/themes", None, 1)


def test_branding_themes_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.themes.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.themes.create(
            borders=BrandingThemeBorders(
                button_border_radius=10,
                button_border_weight=10,
                buttons_style="pill",
                input_border_radius=10,
                input_border_weight=3,
                inputs_style="pill",
                show_widget_shadow=True,
                widget_border_weight=10,
                widget_corner_radius=50,
            ),
            colors=BrandingThemeColors(
                body_text="body_text",
                error="error",
                header="header",
                icons="icons",
                input_background="input_background",
                input_border="input_border",
                input_filled_text="input_filled_text",
                input_labels_placeholders="input_labels_placeholders",
                links_focused_components="links_focused_components",
                primary_button="primary_button",
                primary_button_label="primary_button_label",
                secondary_button_border="secondary_button_border",
                secondary_button_label="secondary_button_label",
                success="success",
                widget_background="widget_background",
                widget_border="widget_border",
            ),
            fonts=BrandingThemeFonts(
                body_text=BrandingThemeFontBodyText(
                    bold=True,
                    size=150,
                ),
                buttons_text=BrandingThemeFontButtonsText(
                    bold=True,
                    size=150,
                ),
                font_url="font_url",
                input_labels=BrandingThemeFontInputLabels(
                    bold=True,
                    size=150,
                ),
                links=BrandingThemeFontLinks(
                    bold=True,
                    size=150,
                ),
                links_style="normal",
                reference_text_size=24,
                subtitle=BrandingThemeFontSubtitle(
                    bold=True,
                    size=150,
                ),
                title=BrandingThemeFontTitle(
                    bold=True,
                    size=150,
                ),
            ),
            page_background=BrandingThemePageBackground(
                background_color="background_color",
                background_image_url="background_image_url",
                page_layout="center",
            ),
            widget=BrandingThemeWidget(
                header_text_alignment="center",
                logo_height=100,
                logo_position="center",
                logo_url="logo_url",
                social_buttons_layout="bottom",
            ),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/themes", None, 1)


def test_branding_themes_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.themes.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.themes.create(
            borders=BrandingThemeBorders(
                button_border_radius=10,
                button_border_weight=10,
                buttons_style="pill",
                input_border_radius=10,
                input_border_weight=3,
                inputs_style="pill",
                show_widget_shadow=True,
                widget_border_weight=10,
                widget_corner_radius=50,
            ),
            colors=BrandingThemeColors(
                body_text="body_text",
                error="error",
                header="header",
                icons="icons",
                input_background="input_background",
                input_border="input_border",
                input_filled_text="input_filled_text",
                input_labels_placeholders="input_labels_placeholders",
                links_focused_components="links_focused_components",
                primary_button="primary_button",
                primary_button_label="primary_button_label",
                secondary_button_border="secondary_button_border",
                secondary_button_label="secondary_button_label",
                success="success",
                widget_background="widget_background",
                widget_border="widget_border",
            ),
            fonts=BrandingThemeFonts(
                body_text=BrandingThemeFontBodyText(
                    bold=True,
                    size=150,
                ),
                buttons_text=BrandingThemeFontButtonsText(
                    bold=True,
                    size=150,
                ),
                font_url="font_url",
                input_labels=BrandingThemeFontInputLabels(
                    bold=True,
                    size=150,
                ),
                links=BrandingThemeFontLinks(
                    bold=True,
                    size=150,
                ),
                links_style="normal",
                reference_text_size=24,
                subtitle=BrandingThemeFontSubtitle(
                    bold=True,
                    size=150,
                ),
                title=BrandingThemeFontTitle(
                    bold=True,
                    size=150,
                ),
            ),
            page_background=BrandingThemePageBackground(
                background_color="background_color",
                background_image_url="background_image_url",
                page_layout="center",
            ),
            widget=BrandingThemeWidget(
                header_text_alignment="center",
                logo_height=100,
                logo_position="center",
                logo_url="logo_url",
                social_buttons_layout="bottom",
            ),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/themes", None, 1)


def test_branding_themes_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "branding.themes.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.branding.themes.create(
            borders=BrandingThemeBorders(
                button_border_radius=10,
                button_border_weight=10,
                buttons_style="pill",
                input_border_radius=10,
                input_border_weight=3,
                inputs_style="pill",
                show_widget_shadow=True,
                widget_border_weight=10,
                widget_corner_radius=50,
            ),
            colors=BrandingThemeColors(
                body_text="body_text",
                error="error",
                header="header",
                icons="icons",
                input_background="input_background",
                input_border="input_border",
                input_filled_text="input_filled_text",
                input_labels_placeholders="input_labels_placeholders",
                links_focused_components="links_focused_components",
                primary_button="primary_button",
                primary_button_label="primary_button_label",
                secondary_button_border="secondary_button_border",
                secondary_button_label="secondary_button_label",
                success="success",
                widget_background="widget_background",
                widget_border="widget_border",
            ),
            fonts=BrandingThemeFonts(
                body_text=BrandingThemeFontBodyText(
                    bold=True,
                    size=150,
                ),
                buttons_text=BrandingThemeFontButtonsText(
                    bold=True,
                    size=150,
                ),
                font_url="font_url",
                input_labels=BrandingThemeFontInputLabels(
                    bold=True,
                    size=150,
                ),
                links=BrandingThemeFontLinks(
                    bold=True,
                    size=150,
                ),
                links_style="normal",
                reference_text_size=24,
                subtitle=BrandingThemeFontSubtitle(
                    bold=True,
                    size=150,
                ),
                title=BrandingThemeFontTitle(
                    bold=True,
                    size=150,
                ),
            ),
            page_background=BrandingThemePageBackground(
                background_color="background_color",
                background_image_url="background_image_url",
                page_layout="center",
            ),
            widget=BrandingThemeWidget(
                header_text_alignment="center",
                logo_height=100,
                logo_position="center",
                logo_url="logo_url",
                social_buttons_layout="bottom",
            ),
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/themes", None, 1)


def test_branding_themes_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.themes.create.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.themes.create(
            borders=BrandingThemeBorders(
                button_border_radius=10,
                button_border_weight=10,
                buttons_style="pill",
                input_border_radius=10,
                input_border_weight=3,
                inputs_style="pill",
                show_widget_shadow=True,
                widget_border_weight=10,
                widget_corner_radius=50,
            ),
            colors=BrandingThemeColors(
                body_text="body_text",
                error="error",
                header="header",
                icons="icons",
                input_background="input_background",
                input_border="input_border",
                input_filled_text="input_filled_text",
                input_labels_placeholders="input_labels_placeholders",
                links_focused_components="links_focused_components",
                primary_button="primary_button",
                primary_button_label="primary_button_label",
                secondary_button_border="secondary_button_border",
                secondary_button_label="secondary_button_label",
                success="success",
                widget_background="widget_background",
                widget_border="widget_border",
            ),
            fonts=BrandingThemeFonts(
                body_text=BrandingThemeFontBodyText(
                    bold=True,
                    size=150,
                ),
                buttons_text=BrandingThemeFontButtonsText(
                    bold=True,
                    size=150,
                ),
                font_url="font_url",
                input_labels=BrandingThemeFontInputLabels(
                    bold=True,
                    size=150,
                ),
                links=BrandingThemeFontLinks(
                    bold=True,
                    size=150,
                ),
                links_style="normal",
                reference_text_size=24,
                subtitle=BrandingThemeFontSubtitle(
                    bold=True,
                    size=150,
                ),
                title=BrandingThemeFontTitle(
                    bold=True,
                    size=150,
                ),
            ),
            page_background=BrandingThemePageBackground(
                background_color="background_color",
                background_image_url="background_image_url",
                page_layout="center",
            ),
            widget=BrandingThemeWidget(
                header_text_alignment="center",
                logo_height=100,
                logo_position="center",
                logo_url="logo_url",
                social_buttons_layout="bottom",
            ),
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/branding/themes", None, 1)


def test_branding_themes_get_default() -> None:
    """Test getDefault endpoint with WireMock"""
    test_id = "branding.themes.get_default.0"
    client = get_client(test_id)
    client.branding.themes.get_default()
    verify_request_count(test_id, "GET", "/branding/themes/default", None, 1)


def test_branding_themes_get_default_throws_unauthorized_error() -> None:
    """Test getDefault endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.themes.get_default.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.themes.get_default()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/themes/default", None, 1)


def test_branding_themes_get_default_throws_forbidden_error() -> None:
    """Test getDefault endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.themes.get_default.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.themes.get_default()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/themes/default", None, 1)


def test_branding_themes_get_default_throws_not_found_error() -> None:
    """Test getDefault endpoint error response (NotFoundError) with WireMock"""
    test_id = "branding.themes.get_default.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.branding.themes.get_default()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/themes/default", None, 1)


def test_branding_themes_get_default_throws_too_many_requests_error() -> None:
    """Test getDefault endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.themes.get_default.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.themes.get_default()
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/themes/default", None, 1)


def test_branding_themes_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "branding.themes.get.0"
    client = get_client(test_id)
    client.branding.themes.get(
        theme_id="themeId",
    )
    verify_request_count(test_id, "GET", "/branding/themes/themeId", None, 1)


def test_branding_themes_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.themes.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.themes.get(
            theme_id="themeId",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/themes/themeId", None, 1)


def test_branding_themes_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.themes.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.themes.get(
            theme_id="themeId",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/themes/themeId", None, 1)


def test_branding_themes_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "branding.themes.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.branding.themes.get(
            theme_id="themeId",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/themes/themeId", None, 1)


def test_branding_themes_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.themes.get.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.themes.get(
            theme_id="themeId",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/branding/themes/themeId", None, 1)


def test_branding_themes_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "branding.themes.delete.0"
    client = get_client(test_id)
    client.branding.themes.delete(
        theme_id="themeId",
    )
    verify_request_count(test_id, "DELETE", "/branding/themes/themeId", None, 1)


def test_branding_themes_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.themes.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.themes.delete(
            theme_id="themeId",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/branding/themes/themeId", None, 1)


def test_branding_themes_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.themes.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.themes.delete(
            theme_id="themeId",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/branding/themes/themeId", None, 1)


def test_branding_themes_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "branding.themes.delete.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.branding.themes.delete(
            theme_id="themeId",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/branding/themes/themeId", None, 1)


def test_branding_themes_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.themes.delete.4"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.themes.delete(
            theme_id="themeId",
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/branding/themes/themeId", None, 1)


def test_branding_themes_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "branding.themes.update.0"
    client = get_client(test_id)
    client.branding.themes.update(
        theme_id="themeId",
        borders=BrandingThemeBorders(
            button_border_radius=1.1,
            button_border_weight=1.1,
            buttons_style="pill",
            input_border_radius=1.1,
            input_border_weight=1.1,
            inputs_style="pill",
            show_widget_shadow=True,
            widget_border_weight=1.1,
            widget_corner_radius=1.1,
        ),
        colors=BrandingThemeColors(
            body_text="body_text",
            error="error",
            header="header",
            icons="icons",
            input_background="input_background",
            input_border="input_border",
            input_filled_text="input_filled_text",
            input_labels_placeholders="input_labels_placeholders",
            links_focused_components="links_focused_components",
            primary_button="primary_button",
            primary_button_label="primary_button_label",
            secondary_button_border="secondary_button_border",
            secondary_button_label="secondary_button_label",
            success="success",
            widget_background="widget_background",
            widget_border="widget_border",
        ),
        fonts=BrandingThemeFonts(
            body_text=BrandingThemeFontBodyText(
                bold=True,
                size=1.1,
            ),
            buttons_text=BrandingThemeFontButtonsText(
                bold=True,
                size=1.1,
            ),
            font_url="font_url",
            input_labels=BrandingThemeFontInputLabels(
                bold=True,
                size=1.1,
            ),
            links=BrandingThemeFontLinks(
                bold=True,
                size=1.1,
            ),
            links_style="normal",
            reference_text_size=1.1,
            subtitle=BrandingThemeFontSubtitle(
                bold=True,
                size=1.1,
            ),
            title=BrandingThemeFontTitle(
                bold=True,
                size=1.1,
            ),
        ),
        page_background=BrandingThemePageBackground(
            background_color="background_color",
            background_image_url="background_image_url",
            page_layout="center",
        ),
        widget=BrandingThemeWidget(
            header_text_alignment="center",
            logo_height=1.1,
            logo_position="center",
            logo_url="logo_url",
            social_buttons_layout="bottom",
        ),
    )
    verify_request_count(test_id, "PATCH", "/branding/themes/themeId", None, 1)


def test_branding_themes_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "branding.themes.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.branding.themes.update(
            theme_id="themeId",
            borders=BrandingThemeBorders(
                button_border_radius=10,
                button_border_weight=10,
                buttons_style="pill",
                input_border_radius=10,
                input_border_weight=3,
                inputs_style="pill",
                show_widget_shadow=True,
                widget_border_weight=10,
                widget_corner_radius=50,
            ),
            colors=BrandingThemeColors(
                body_text="body_text",
                error="error",
                header="header",
                icons="icons",
                input_background="input_background",
                input_border="input_border",
                input_filled_text="input_filled_text",
                input_labels_placeholders="input_labels_placeholders",
                links_focused_components="links_focused_components",
                primary_button="primary_button",
                primary_button_label="primary_button_label",
                secondary_button_border="secondary_button_border",
                secondary_button_label="secondary_button_label",
                success="success",
                widget_background="widget_background",
                widget_border="widget_border",
            ),
            fonts=BrandingThemeFonts(
                body_text=BrandingThemeFontBodyText(
                    bold=True,
                    size=150,
                ),
                buttons_text=BrandingThemeFontButtonsText(
                    bold=True,
                    size=150,
                ),
                font_url="font_url",
                input_labels=BrandingThemeFontInputLabels(
                    bold=True,
                    size=150,
                ),
                links=BrandingThemeFontLinks(
                    bold=True,
                    size=150,
                ),
                links_style="normal",
                reference_text_size=24,
                subtitle=BrandingThemeFontSubtitle(
                    bold=True,
                    size=150,
                ),
                title=BrandingThemeFontTitle(
                    bold=True,
                    size=150,
                ),
            ),
            page_background=BrandingThemePageBackground(
                background_color="background_color",
                background_image_url="background_image_url",
                page_layout="center",
            ),
            widget=BrandingThemeWidget(
                header_text_alignment="center",
                logo_height=100,
                logo_position="center",
                logo_url="logo_url",
                social_buttons_layout="bottom",
            ),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/themes/themeId", None, 1)


def test_branding_themes_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "branding.themes.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.branding.themes.update(
            theme_id="themeId",
            borders=BrandingThemeBorders(
                button_border_radius=10,
                button_border_weight=10,
                buttons_style="pill",
                input_border_radius=10,
                input_border_weight=3,
                inputs_style="pill",
                show_widget_shadow=True,
                widget_border_weight=10,
                widget_corner_radius=50,
            ),
            colors=BrandingThemeColors(
                body_text="body_text",
                error="error",
                header="header",
                icons="icons",
                input_background="input_background",
                input_border="input_border",
                input_filled_text="input_filled_text",
                input_labels_placeholders="input_labels_placeholders",
                links_focused_components="links_focused_components",
                primary_button="primary_button",
                primary_button_label="primary_button_label",
                secondary_button_border="secondary_button_border",
                secondary_button_label="secondary_button_label",
                success="success",
                widget_background="widget_background",
                widget_border="widget_border",
            ),
            fonts=BrandingThemeFonts(
                body_text=BrandingThemeFontBodyText(
                    bold=True,
                    size=150,
                ),
                buttons_text=BrandingThemeFontButtonsText(
                    bold=True,
                    size=150,
                ),
                font_url="font_url",
                input_labels=BrandingThemeFontInputLabels(
                    bold=True,
                    size=150,
                ),
                links=BrandingThemeFontLinks(
                    bold=True,
                    size=150,
                ),
                links_style="normal",
                reference_text_size=24,
                subtitle=BrandingThemeFontSubtitle(
                    bold=True,
                    size=150,
                ),
                title=BrandingThemeFontTitle(
                    bold=True,
                    size=150,
                ),
            ),
            page_background=BrandingThemePageBackground(
                background_color="background_color",
                background_image_url="background_image_url",
                page_layout="center",
            ),
            widget=BrandingThemeWidget(
                header_text_alignment="center",
                logo_height=100,
                logo_position="center",
                logo_url="logo_url",
                social_buttons_layout="bottom",
            ),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/themes/themeId", None, 1)


def test_branding_themes_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "branding.themes.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.branding.themes.update(
            theme_id="themeId",
            borders=BrandingThemeBorders(
                button_border_radius=10,
                button_border_weight=10,
                buttons_style="pill",
                input_border_radius=10,
                input_border_weight=3,
                inputs_style="pill",
                show_widget_shadow=True,
                widget_border_weight=10,
                widget_corner_radius=50,
            ),
            colors=BrandingThemeColors(
                body_text="body_text",
                error="error",
                header="header",
                icons="icons",
                input_background="input_background",
                input_border="input_border",
                input_filled_text="input_filled_text",
                input_labels_placeholders="input_labels_placeholders",
                links_focused_components="links_focused_components",
                primary_button="primary_button",
                primary_button_label="primary_button_label",
                secondary_button_border="secondary_button_border",
                secondary_button_label="secondary_button_label",
                success="success",
                widget_background="widget_background",
                widget_border="widget_border",
            ),
            fonts=BrandingThemeFonts(
                body_text=BrandingThemeFontBodyText(
                    bold=True,
                    size=150,
                ),
                buttons_text=BrandingThemeFontButtonsText(
                    bold=True,
                    size=150,
                ),
                font_url="font_url",
                input_labels=BrandingThemeFontInputLabels(
                    bold=True,
                    size=150,
                ),
                links=BrandingThemeFontLinks(
                    bold=True,
                    size=150,
                ),
                links_style="normal",
                reference_text_size=24,
                subtitle=BrandingThemeFontSubtitle(
                    bold=True,
                    size=150,
                ),
                title=BrandingThemeFontTitle(
                    bold=True,
                    size=150,
                ),
            ),
            page_background=BrandingThemePageBackground(
                background_color="background_color",
                background_image_url="background_image_url",
                page_layout="center",
            ),
            widget=BrandingThemeWidget(
                header_text_alignment="center",
                logo_height=100,
                logo_position="center",
                logo_url="logo_url",
                social_buttons_layout="bottom",
            ),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/themes/themeId", None, 1)


def test_branding_themes_update_throws_not_found_error() -> None:
    """Test update endpoint error response (NotFoundError) with WireMock"""
    test_id = "branding.themes.update.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.branding.themes.update(
            theme_id="themeId",
            borders=BrandingThemeBorders(
                button_border_radius=10,
                button_border_weight=10,
                buttons_style="pill",
                input_border_radius=10,
                input_border_weight=3,
                inputs_style="pill",
                show_widget_shadow=True,
                widget_border_weight=10,
                widget_corner_radius=50,
            ),
            colors=BrandingThemeColors(
                body_text="body_text",
                error="error",
                header="header",
                icons="icons",
                input_background="input_background",
                input_border="input_border",
                input_filled_text="input_filled_text",
                input_labels_placeholders="input_labels_placeholders",
                links_focused_components="links_focused_components",
                primary_button="primary_button",
                primary_button_label="primary_button_label",
                secondary_button_border="secondary_button_border",
                secondary_button_label="secondary_button_label",
                success="success",
                widget_background="widget_background",
                widget_border="widget_border",
            ),
            fonts=BrandingThemeFonts(
                body_text=BrandingThemeFontBodyText(
                    bold=True,
                    size=150,
                ),
                buttons_text=BrandingThemeFontButtonsText(
                    bold=True,
                    size=150,
                ),
                font_url="font_url",
                input_labels=BrandingThemeFontInputLabels(
                    bold=True,
                    size=150,
                ),
                links=BrandingThemeFontLinks(
                    bold=True,
                    size=150,
                ),
                links_style="normal",
                reference_text_size=24,
                subtitle=BrandingThemeFontSubtitle(
                    bold=True,
                    size=150,
                ),
                title=BrandingThemeFontTitle(
                    bold=True,
                    size=150,
                ),
            ),
            page_background=BrandingThemePageBackground(
                background_color="background_color",
                background_image_url="background_image_url",
                page_layout="center",
            ),
            widget=BrandingThemeWidget(
                header_text_alignment="center",
                logo_height=100,
                logo_position="center",
                logo_url="logo_url",
                social_buttons_layout="bottom",
            ),
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/themes/themeId", None, 1)


def test_branding_themes_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "branding.themes.update.5"
    client = get_client(test_id)
    with pytest.raises(TooManyRequestsError) as exc_info:
        client.branding.themes.update(
            theme_id="themeId",
            borders=BrandingThemeBorders(
                button_border_radius=10,
                button_border_weight=10,
                buttons_style="pill",
                input_border_radius=10,
                input_border_weight=3,
                inputs_style="pill",
                show_widget_shadow=True,
                widget_border_weight=10,
                widget_corner_radius=50,
            ),
            colors=BrandingThemeColors(
                body_text="body_text",
                error="error",
                header="header",
                icons="icons",
                input_background="input_background",
                input_border="input_border",
                input_filled_text="input_filled_text",
                input_labels_placeholders="input_labels_placeholders",
                links_focused_components="links_focused_components",
                primary_button="primary_button",
                primary_button_label="primary_button_label",
                secondary_button_border="secondary_button_border",
                secondary_button_label="secondary_button_label",
                success="success",
                widget_background="widget_background",
                widget_border="widget_border",
            ),
            fonts=BrandingThemeFonts(
                body_text=BrandingThemeFontBodyText(
                    bold=True,
                    size=150,
                ),
                buttons_text=BrandingThemeFontButtonsText(
                    bold=True,
                    size=150,
                ),
                font_url="font_url",
                input_labels=BrandingThemeFontInputLabels(
                    bold=True,
                    size=150,
                ),
                links=BrandingThemeFontLinks(
                    bold=True,
                    size=150,
                ),
                links_style="normal",
                reference_text_size=24,
                subtitle=BrandingThemeFontSubtitle(
                    bold=True,
                    size=150,
                ),
                title=BrandingThemeFontTitle(
                    bold=True,
                    size=150,
                ),
            ),
            page_background=BrandingThemePageBackground(
                background_color="background_color",
                background_image_url="background_image_url",
                page_layout="center",
            ),
            widget=BrandingThemeWidget(
                header_text_alignment="center",
                logo_height=100,
                logo_position="center",
                logo_url="logo_url",
                social_buttons_layout="bottom",
            ),
        )
    assert exc_info.value.status_code == 429
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/branding/themes/themeId", None, 1)
