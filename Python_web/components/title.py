import reflex as rx
import Python_web.styles.styles as styles

def title (text:str) -> rx.Component:
    return rx.heading (
            text,
            size="6",
            style=styles.tittle_style
        )
