from enum import Enum
import reflex as rx
from .colors import Color as Color
from .colors import TextColor as TextColor
from .fonts import Font as Font
from .fonts import FontWeight

# Constants
MAX_WIDTH = "680px"

# Sizes

STYLESHEETS = [
        "https://fonts.googleapis.com/css2?family=Poppins:wght@300;500;700&display=swap",
        "https://fonts.googleapis.com/css2?family=Comfortaa:wght@500&display=swap",
        "/custom.css"
    ]




class Size (Enum):
    ZERO = "0px !important"
    SMALL = " 0.5em"
    MEDIUM = "0.9em"
    DEFAULT = "1em"
    LARGE = "1.5em"
    BIG = "2em"
    VERY_BIG = "4em"

# Styles 

BASE_STYLES = {
    "font_family": Font.DEFAULT.value,
    "font_weight": FontWeight.BOLD.value,
    rx.heading: {
        "color":TextColor.HEADER.value,
        "font_family": Font.TITLE.value
    },
    "background_color": Color.BACKGROUND.value,
    rx.button: {
        "width": "100%",
        "height": "100%",
        "display":"block",
        "padding": Size.SMALL.value,
        "border_radius" : Size.DEFAULT.value,
        "cursor": "pointer",
        "background_color": Color.CONTENT.value,
        "color":TextColor.HEADER.value,
        "_hover": {
            "background_color": Color.SECONDARY.value
        }
    },
    rx.link : {
        "text_decoration": "none",
        "_hover" : {}
    }
}

tittle_style = dict (
        size="4",
        width="100%",
        padding_top=Size.DEFAULT.value,
        color=TextColor.HEADER.value
    )

button_tittle_style = dict (
    font_family= Font.TITLE.value,
    font_weight= FontWeight.BOLD.value,
    font_size = Size.DEFAULT.value,
    color=TextColor.HEADER.value
)

button_body_style = dict (
    font_size = Size.SMALL.value,
    color=TextColor.HEADER.value
)

navbar_tittle_style = dict (
    font_family=Font.LOGO.value,
    font_weight=FontWeight.MEDIUM.value,
    font_size=Size.LARGE.value
)