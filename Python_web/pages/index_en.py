import reflex as rx
import Python_web.views.utils as utils
from Python_web.components.navbar import navbar
from Python_web.components.footer import footer
from Python_web.views.header import header
from Python_web.views.content import content
import Python_web.styles.styles as styles
from Python_web.styles.styles import Size
from Python_web.views.routes import Routes


@rx.page(
      route=Routes.INDEX_EN.value,
      title=utils.title_en,
      description=utils.description_en,
)
def index_en() -> rx.Component:
   return rx.box (
    navbar("en"),
    rx.center(
        rx.vstack(   
            header("en"),
            content("en"),
            footer("en"),
            align="center",
            width="100%",
            max_width= styles.MAX_WIDTH,
            margin_y=Size.BIG.value,
            padding_x=Size.BIG.value,
        )
    )
)
