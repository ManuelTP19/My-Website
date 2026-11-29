import reflex as rx
from Python_web.styles.styles import Size as Size
from Python_web.styles.colors import TextColor, Color
from Python_web.components.title import title


def Section (title: str, items: list[str]) -> rx.Component:
    return rx.accordion.root(
        rx.accordion.item(
            header=rx.hstack(
                rx.text(title, color=Color.PRIMARY.value, size="3"),
                rx.text(f"{len(items)}", color=TextColor.BODY.value, size="3"),
                align="center",
            ),
            content=rx.flex(
                *[rx.badge(item) for item in items],
                wrap="wrap",
                spacing="2"
            ),
            value=title,
        ),
        type="multiple",
        width="100%",
        variant="outline",
        color_scheme="blue",
        radius="full"
    )