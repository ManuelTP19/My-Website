import reflex as rx
from Python_web.styles.colors import Color, TextColor

def feedback_button(tooltip: str, href: str) -> rx.Component:
    return rx.tooltip(
        rx.link(
            rx.button(
                rx.image(
                    src="/icons/comment.svg",
                    width="18px",
                    height="18px",
                    object_fit="contain",
                ),
                display="flex",
                align_items="center",
                justify_content="center",
                width="36px",
                height="36px",
                padding="0",
                background_color="transparent",
                border=f"2px solid {Color.PRIMARY.value}",
                border_radius="9999px",
                cursor="pointer",
                transition="all 0.2s ease",
                _hover={
                    "background_color": "rgba(255, 255, 255, 0.08)",
                    "border_color": Color.PRIMARY.value,
                },
            ),
            href=href,
            is_external=False,
        ),
        content=tooltip
    )