import reflex as rx
from Python_web.styles.colors import TextColor as TextColor
from Python_web.styles.colors import Color as Color
from Python_web.styles.styles import Size as Size
from Python_web.components.link_button import link_button

def Project_Card (title: str, sub_text: str, body: str, tags: list[str], project_url: str, btn_text: str = "Ver Proyecto") -> rx.Component: 
    return rx.vstack(
        rx.hstack(
            rx.text(title, # Title (Titulo del proyecto)
                    size="4",
                    weight="medium",
                    align="left",
                    color=TextColor.HEADER.value,
                    white_space="nowrap",
                    flex="1",
                ),
            rx.box(
                link_button("Ver Proyecto", project_url, "icons/github.svg"),
                width=rx.breakpoints(initial="48%", sm="25%"),
            ),
            width="100%",
            justify="between",
            align="center",
            spacing="2",
        ),
        rx.text(sub_text, # Subtexto (año en que se ha creado)
                size="2",
                weight="medium",
                align="left",
                color=Color.PRIMARY.value
            ),
        rx.text(body, # Body (Descripcion del proyecto)
                size="2",
                weight="medium",
                align="left",
                color=TextColor.BODY.value
            ),
        rx.hstack(
            *[rx.badge(tag) for tag in tags], # Tags 
            wrap="wrap",
            spacing="2",
            variant="outline",
            color_scheme="blue",
            radius="full",
        ),
        width="100%",
        align="stretch",
    )