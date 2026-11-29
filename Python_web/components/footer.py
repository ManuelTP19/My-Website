import reflex as rx
import datetime
from Python_web.styles.styles import Size
from Python_web.styles.colors import TextColor as TextColor

def footer () -> rx.Component:
    return rx.vstack(
        rx.image(
            src="logo_v2.png",
            height=Size.VERY_BIG.value,
            weight= Size.VERY_BIG.value,
            alt="Logotipo de Mane.py. Un logotipo de una m"
        ),
        rx.text(f"© {datetime.date.today().year} José Manuel Trujillo. Todos los derechos reservados.",
                font_size=Size.MEDIUM.value,
                margin_top=Size.ZERO.value
            ),
            align="center",
            margin_bottom=Size.ZERO.value,
            padding_top=Size.BIG.value,
            padding_bottom=Size.ZERO.value,

           
            color=TextColor.FOOTER.value
    )