import reflex as rx
import Python_web.styles.styles as styles
from Python_web.styles.styles import Size

def link_button (title: str, url: str, image: str) -> rx.Component:
    return rx.link(
        rx.button(
            rx.hstack(
                rx.image(
                    src=image,
                    width = Size.LARGE.value,
                    height = "Size.BIG.value",
                    alt=title
                ),
                rx.text(title, style={**styles.button_tittle_style, "white_space": "nowrap"}),
                align="center",
                justify="center",
                width="100%",
            ),
            width="100%",
        ),
        href=url,
        is_external= True,
        width="100%"
    )
