import reflex as rx
import Python_web.styles.styles as styles
from Python_web.styles.styles import Size
from Python_web.styles.colors import Color as Color 
from Python_web.views.translations import TEXTS
from Python_web.components.feedback_button import feedback_button
from Python_web.components.translate_button import lang_button 


from Python_web.views.routes import Routes  # <-- Asegúrate de importarlo

def navbar(lang: str = "es", lang_href: str | None = None) -> rx.Component:
    t = TEXTS[lang]
    home_href = Routes.INDEX.value if lang == "es" else Routes.INDEX_EN.value

    return rx.hstack(
        rx.script(f"document.documentElement.lang = '{lang}';"),
        rx.link(
            rx.box(
                rx.text.span("Mane", color=Color.PRIMARY.value),
                rx.text.span(".py", color=Color.SECONDARY.value),
                style=styles.navbar_tittle_style,
            ),
            href=home_href,
            underline="none",
        ),
        rx.spacer(),
        lang_button(t["nav_lang_label"], lang_href or t["nav_lang_href"]),
        feedback_button(t["nav_feedback_tooltip"], t["nav_feedback_href"]),
        position="sticky",
        bg=Color.CONTENT.value,
        padding_x=Size.DEFAULT.value,
        padding_y=Size.SMALL.value,
        z_index="999",
        top="0",
    )

