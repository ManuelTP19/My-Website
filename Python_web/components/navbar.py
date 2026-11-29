import reflex as rx
import Python_web.styles.styles as styles
from Python_web.styles.styles import Size
from Python_web.styles.colors import Color as Color
from Python_web.styles.styles import navbar_tittle_style 


def navbar () -> rx.Component:
    return rx.hstack(
    rx.box(
        rx.text.span("Mane", color=Color.PRIMARY.value),
        rx.text.span(".py", color=Color.SECONDARY.value),
        style=styles.navbar_tittle_style
    ),
        position="sticky",
        bg=Color.CONTENT.value,
        padding_x=Size.DEFAULT.value,
        padding_y=Size.SMALL.value,
        z_index="999",
        top="0"
    )

