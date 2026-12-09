import reflex as rx
from Python_web.styles.styles import Size as Size
from Python_web.styles.colors import TextColor, Color
from Python_web.views.translations import TEXTS

def form(lang: str = "es") -> rx.Component:
    t = TEXTS[lang]
    return rx.box(
        rx.form(
            rx.vstack(
                rx.heading(
                    t["feedback_title"],
                    size="6",
                    color=TextColor.HEADER.value,
                    text_align="center",
                ),
                rx.text(
                    t["feedback_subtitle"],
                    color=TextColor.BODY.value,
                    text_align="center",
                    size="3",
                ),
                rx.input(
                    placeholder=t["feedback_name_placeholder"],
                    name="name",
                    color=TextColor.BODY.value,
                    width="100%",
                ),
                rx.text_area(
                    placeholder=t["feedback_message_placeholder"],
                    name="feedback",
                    color=TextColor.BODY.value,
                    width="100%",
                    min_height="120px",
                ),
                rx.button(
                    t["feedback_submit"],
                    type="submit",
                    width="100%",
                    cursor="pointer",
                ),
                spacing="4",
                align="center",
                width="100%",
            ),
            width="100%",
            # on_submit=handle_feedback_submission,
        ),
        width="100%",
        max_width="480px",
        padding=Size.BIG.value, 
        border_radius="12px",
        border="1px solid rgba(255, 255, 255, 0.1)",
        background="rgba(255, 255, 255, 0.03)",
    )