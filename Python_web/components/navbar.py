import reflex as rx
import Python_web.styles.styles as styles
from Python_web.styles.styles import Size
from Python_web.styles.colors import Color as Color 
from Python_web.views.translations import TEXTS



def navbar (lang: str = "es") -> rx.Component:
    t = TEXTS[lang]
    return rx.hstack(
    rx.script(f"document.documentElement.lang = '{lang}';"),
    rx.box(
        rx.text.span("Mane", color=Color.PRIMARY.value),
        rx.text.span(".py", color=Color.SECONDARY.value),
        style=styles.navbar_tittle_style
    ),
    rx.spacer(),
        rx.link(
            rx.button(
                t["nav_lang_label"],
                variant="outline",
                size="2",
                cursor="pointer",
                access_key="l",
            ),
            href=t["nav_lang_href"],
        ),
        position="sticky",
        bg=Color.CONTENT.value,
        padding_x=Size.DEFAULT.value,
        padding_y=Size.SMALL.value,
        z_index="999",
        top="0"
    )

