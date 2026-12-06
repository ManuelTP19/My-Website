import reflex as rx
from Python_web.components.title import title
from Python_web.components.sections import Section
from Python_web.components.timeline import timeline
from Python_web.components.project_card import Project_Card
from Python_web.styles.const import Project
from Python_web.views.translations import TEXTS


def content(lang: str = "es") -> rx.Component:
    t = TEXTS[lang]
    return rx.vstack(
        title(t["skills_title"]),
        Section(t["skills_languages"], ["Python", "Java"]),
        Section(t["skills_desktop"], ["Reflex", "Qt Designer"]),
        Section(t["skills_backend"], ["FastAPI", "MongoDB", "Vercel"]),
        Section(t["skills_testing"], ["Thunder Client"]),
        Section(t["skills_tools"], ["Git", "GitHub"]),
        Section(t["skills_ai"], ["Gemini", "GitHub Copilot"]),
        Section(t["skills_focus"], ["API Development", "Web & Mobile Dev", "Cloud"]),
        Section(t["skills_learning"], ["Docker", "Dart", "MySQL", "PostgreSQL", "Junit", "Pytest", "Spring Boot", "Django", "Flutter"]),

        title(t["projects_title"]),  # Se actualizara cuando se agreguen proyectos
        rx.grid(
            rx.card(
                Project_Card(
                    t["project_1_title"],
                    "2026",
                    t["project_1_desc"],
                    ["Python", "Reflex", "FastAPI"],
                    Project.PROJECT_ONE.value,
                    t["project_btn"],
                )
            ),
            columns=rx.breakpoints(initial="1", sm="1"),
            spacing="3",
            width="100%",
            align="center",
        ),

        title(t["academic_title"]),
        rx.grid(
            rx.card(
                timeline(
                    "Instituto Tecnológico de Celaya",
                    t["academic_degree"],
                    t["academic_dates"],
                    "/Tecno.png",
                )
            ),
            columns=rx.breakpoints(initial="1", sm="1"),  # Al ir agregando certificados, estudios, etc se cambia sm="2"
            spacing="3",
            width="100%",
            align="start",
        ),

        spacing="4",
        width="100%",
        align="start",
    )
