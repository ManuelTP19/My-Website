import reflex as rx
import datetime
from Python_web.styles.styles import Size
from Python_web.styles.colors import TextColor
from Python_web.views.translations import TEXTS


def footer(lang: str = "es") -> rx.Component:
    t = TEXTS[lang]
    return rx.vstack(
        rx.image(
            src="/logo_v2.png",
            height=Size.VERY_BIG.value,
            width=Size.VERY_BIG.value,
            alt="Logotipo de Mane.py. Un logotipo de una m",
        ),
        rx.text(
            f"© {datetime.date.today().year} {t['footer_rights']}",
            font_size=Size.MEDIUM.value,
            margin_top=Size.ZERO.value,
            text_align="center",         # Centra el texto cuando baja a 2 líneas en móvil
        ),
        align="center",
        width="100%",                    # Asegura que ocupe todo el ancho disponible
        margin_bottom=Size.ZERO.value,
        padding_top=Size.BIG.value,
        padding_bottom=Size.BIG.value,   # Respiro abajo consistente en index y feedback
        padding_x=Size.DEFAULT.value,    # Evita que el texto toque los bordes en celular
        color=TextColor.FOOTER.value,
    )