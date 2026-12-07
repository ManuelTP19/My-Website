import reflex as rx
from Python_web.styles.colors import Color, TextColor

def lang_button(label: str, href: str) -> rx.Component:
    return rx.tooltip(
        rx.link(
            rx.button(
                label,
                display="flex",
                align_items="center",
                justify_content="center",
                width="36px",
                height="36px",
                padding="0",
                color=TextColor.BODY.value,
                font_size="0.8em",
                font_weight="600",
                background_color="transparent",
                border=f"2px solid {Color.PRIMARY.value}",
                border_radius="9999px",
                cursor="pointer",
                access_key="l",
                transition="all 0.2s ease",
                _hover={
                    "background_color": "rgba(255, 255, 255, 0.08)",
                    "border_color": Color.PRIMARY.value,
                },
            ),
            href=href,
        ),
        content="Cambiar idioma" if label == "EN" else "Switch language",
    )