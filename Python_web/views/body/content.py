import reflex as rx
from Python_web.components.title import title 
from Python_web.styles.styles import Size as Size
from Python_web.styles.const import Const
from Python_web.styles.colors import TextColor
from Python_web.components.sections import Section
from Python_web.components.timeline import timeline 
from Python_web.components.project_card import Project_Card
from Python_web.styles.const import Project as Project


def content () -> rx.Component:
    return rx.vstack (
        title("Skills & Technologies"),
        Section("Languages", ["Python", "Java"]),
        Section("Desktop & UI", ["Reflex","Qt Designer"]),
        Section("Backend & Cloud", ["FastAPI", "MongoDB", "Vercel"]),
        Section("Testing", ["Thunder Client"]),
        Section("Tools & Practices", ["Git", "GitHub"]),
        Section("AI Tools", ["Gemini", "GitHub Copilot"]),
        Section("Focus Areas", ["API Development", "Web & Mobile Dev", "Cloud"]),
        Section("Learning Next", ["Docker","Dart","MySQL","PostgreSQL", "Junit", "Pytest", "Spring Boot", "Django","Flutter"]),

        title("Featured Projects"), # Se actualizara cuando se agreguen proyectos
        rx.grid(
            rx.card(Project_Card("My Website","2026 - Actualidad","Sitio web personal y portafolio interactivo desarollado completamente en Python utilizando Reflex. Implementa una arquitectura moderna de componentes reactivos, diseño responsivo y despliegue optimizado en producción.",["Python","Reflex","FastAPI"], Project.PROJECT_ONE.value)),
            columns=rx.breakpoints(initial="1", sm="1"),
            spacing="3",
            width="100%",
            align="center"
        ),

        title("Academic Background"),
        rx.grid(
        rx.card(timeline("Instituto Tecnológico de Celaya","Ingeniería en Sistemas Computacionales","Agosto 2024 - Actualidad","Tecno.png")),
        columns=rx.breakpoints(initial="1", sm="1"), # Al ir agregando certificados, estudios, etc se cambia sm="2"
        spacing="3",
        width="100%",
        align="start"
        ),

        spacing="4",
        width="100%",
        align="start",
    )
