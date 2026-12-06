import reflex as rx
import Python_web.styles.styles as styles
from Python_web.pages.index import index
from Python_web.pages.index_en import index_en

app = rx.App(
    stylesheets=styles.STYLESHEETS,   
    style=styles.BASE_STYLES,
    head_components=[
        rx.el.link(rel="icon", href="/logo_v2.png", type="image/png"),
    ],
    html_lang="es"
)
