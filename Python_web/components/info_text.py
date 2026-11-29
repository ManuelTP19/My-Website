import reflex as rx
from Python_web.styles.styles import Size as Size
from Python_web.styles.colors import TextColor as TextColor
from Python_web.styles.colors import Color as Color

def info_text (tittle:str, body:str) -> rx.Component:
    return rx.box(
        rx.text.span(
            tittle,
            font_weight="bold",
            color=Color.PRIMARY.value
        ),
        f" {body}",
        font_size=Size.MEDIUM.value,
        color=TextColor.BODY.value,
        white_space="nowrap",
        text_align="center",
    )