import reflex as rx
from Python_web.components.link_icon import link_icon
from Python_web.components.info_text import info_text
from Python_web.styles.styles import Size
from Python_web.styles.colors import TextColor 
from Python_web.styles.fonts import Font as Font
from Python_web.styles.fonts import FontWeight as FontWeight
from Python_web.styles.colors import Color
from Python_web.styles.const import Const as Const



def header() -> rx.Component:
    return rx.vstack(
        rx.hstack(
            rx.avatar(
                      size="7",
                      radius="full",
                      src="avatar.jpeg",
                      padding="2px",
                      border="4px solid",
                      border_color=Color.PRIMARY.value
            ),
            rx.vstack(
            rx.heading (
                "José Manuel Trujillo Parada",
                size="6"
            ),
            rx.text(
                "@Mane_TP",
                size="2",
                margin_top=Size.ZERO.value,
                color=TextColor.BODY.value
            ),
                rx.hstack(
                link_icon("icons/github.svg", Const.GITHUB.value, "GitHub"),
                link_icon("icons/linkedin.svg", Const.LINKEDIN.value, "LinkedIn"),
                link_icon("icons/email.svg", Const.GMAIL.value, "Gmail"),
                align="start",
                spacing="4",
                ),
                spacing="2"
            ),
            align="center",
        ),
        rx.grid(
            rx.card(info_text("5to", "Semestre")),
            rx.card(info_text("1", "Proyecto")), # Conforme se sumen nuevas cosas se actualizara este apartado 
            rx.card(info_text("0", "Apps creadas")),
            rx.card(info_text("0", "Certificados")),
            columns=rx.breakpoints(initial="2", sm="4"),
            spacing="3",
            width="100%",
            align="center"
        ),
        rx.text(
            "Estudiante de Ingeniería en Sistemas Computacionales en el TecNM Celaya. Desarrollo aplicaciones backend y soluciones de software.",
            size="3",
            color=TextColor.BODY.value,
            text_align=rx.breakpoints(initial="left", sm="center")
        ),
        align="start",
        spacing="5",
        width="100%"
    )