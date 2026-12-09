import reflex as rx
import Python_web.views.utils as utils
from Python_web.components.navbar import navbar
from Python_web.components.footer import footer
from Python_web.views.feedback_form import form
import Python_web.styles.styles as styles
from Python_web.styles.styles import Size
from Python_web.views.routes import Routes

def feedback_page(lang: str) -> rx.Component:
    lang_href = Routes.FEEDBACK_EN.value if lang == "es" else Routes.FEEDBACK.value
    return rx.vstack(
        navbar(lang, lang_href=lang_href),
        rx.center(
            form(lang),
            width="100%",
            flex="1",
            padding_x="1em",   # Margen en celulares para que no se pegue a los bordes
            padding_y="2em",   # Aire arriba y abajo si la pantalla es muy bajita
        ),
        footer(lang),
        min_height="100dvh",   # Se ajusta al alto real de cualquier pantalla
        width="100%",
        spacing="0",
        align="stretch",
        padding_bottom="2em",
    )

@rx.page(
      route=Routes.FEEDBACK.value,
      title=utils.title_es,
      description=utils.description_es,
)
def feedback() -> rx.Component:
    return feedback_page("es")

@rx.page(
      route=Routes.FEEDBACK_EN.value,
      title=utils.title_en,
      description=utils.description_en,
)
def feedback_en() -> rx.Component:
    return feedback_page("en")