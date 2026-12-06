import reflex as rx
from Python_web.components.link_icon import link_icon
from Python_web.components.info_text import info_text
from Python_web.styles.styles import Size
from Python_web.styles.colors import TextColor, Color
from Python_web.styles.const import Const
from Python_web.views.translations import TEXTS


def header(lang: str = "es") -> rx.Component:
    t = TEXTS[lang]
    return rx.vstack(
        rx.hstack(
            rx.avatar(
                size="7",
                radius="full",
                src="/avatar.jpeg",
                padding="2px",
                border="4px solid",
                border_color=Color.PRIMARY.value,
            ),
            rx.vstack(
                rx.heading(
                    "José Manuel Trujillo Parada",
                    size="6",
                ),
                rx.text(
                    "@Mane_TP",
                    size="2",
                    margin_top=Size.ZERO.value,
                    color=TextColor.BODY.value,
                ),
                rx.hstack(
                    link_icon("/icons/github.svg", Const.GITHUB.value, "GitHub"),
                    link_icon("/icons/linkedin.svg", Const.LINKEDIN.value, "LinkedIn"),
                    link_icon("/icons/email.svg", Const.GMAIL.value, "Gmail"),
                    align="start",
                    spacing="4",
                ),
                spacing="2",
            ),
            align="center",
        ),
        rx.grid(
            rx.card(info_text(t["stat_semester_num"], t["stat_semester_label"])),
            rx.card(info_text("1", t["stat_projects_label"])),  # Conforme se sumen nuevas cosas se actualizara este apartado
            rx.card(info_text("0", t["stat_apps_label"])),
            rx.card(info_text("0", t["stat_certs_label"])),
            columns=rx.breakpoints(initial="2", sm="4"),
            spacing="3",
            width="100%",
            align="center",
        ),
        rx.text(
            t["bio"],
            size="3",
            color=TextColor.BODY.value,
            text_align=rx.breakpoints(initial="left", sm="center"),
        ),
        align="start",
        spacing="5",
        width="100%",
    )