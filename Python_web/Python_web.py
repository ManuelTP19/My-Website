import reflex as rx
import Python_web.styles.styles as styles
from Python_web.pages.index import index, index_en
from Python_web.pages.feedback import feedback, feedback_en

app = rx.App(
    theme=rx.theme(
        appearance="dark",
    ),
    stylesheets=styles.STYLESHEETS,   
    style=styles.BASE_STYLES,
    head_components=[
        rx.el.link(rel="icon", href="/logo_v2.png", type="image/png"),
    ],
    html_lang="es"
)
