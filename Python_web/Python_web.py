import reflex as rx
from Python_web.components.navbar import navbar
from Python_web.components.footer import footer
from Python_web.views.header.header import header
from Python_web.views.body.content import content
import Python_web.styles.styles as styles
from Python_web.styles.styles import Size

#class State (rx.State):
    #pass


def index () -> rx.Component:
   return rx.box (
    navbar(),
    rx.center(
        rx.vstack(   
            header(),
            content(),
            footer(),
            align="center",
            width="100%",
            max_width= styles.MAX_WIDTH,
            margin_y=Size.BIG.value,
            padding_x=Size.BIG.value,
        )
    )
)



app = rx.App(
    stylesheets=styles.STYLESHEETS,   
    style=styles.BASE_STYLES,
    head_components=[
        rx.el.link(rel="icon", href="/logo_v2.png", type="image/png"),
    ],
)
app.add_page(
    index,
    title="Mane | El codigo es poesía"
)
app._compile()