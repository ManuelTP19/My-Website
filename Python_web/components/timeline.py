import reflex as rx
from Python_web.styles.colors import TextColor as TextColor
from Python_web.styles.colors import Color as Color
from Python_web.styles.styles import Size as Size

def timeline (title: str, body: str, final: str, image: str)-> rx.Component:
    return rx.vstack(
        rx.image(src=image,
                 alt=title,
                 height=Size.VERY_BIG.value,
                 weight= Size.VERY_BIG.value
            ),
        rx.text(title,
                size="4",
                weight="medium",
                align="left",
                color=TextColor.HEADER.value
            ),
        rx.text(body,
                size="2",
                weight="medium",
                align="left",
                color=Color.PRIMARY.value
            ),
        rx.text(final,
                size="2",
                weight="medium",
                align="left",
                color=TextColor.BODY.value
            ),
            spacing="2",
            width="100%",
            align="start",
    )

