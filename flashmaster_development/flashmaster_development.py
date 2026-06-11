import reflex as rx
from flashmaster_development.components.layout import page_layout
from flashmaster_development.components.landing import landing_page
from flashmaster_development.components.dashboard import dashboard_page
from flashmaster_development.components.flashcards import flashcards_page
from flashmaster_development.components.flashcard_detail import flashcard_detail_page
from flashmaster_development.components.difficult import difficult_page
from flashmaster_development.components.study import study_page
from flashmaster_development.components.statistics import statistics_page
from flashmaster_development.components.settings import settings_page
from flashmaster_development.components.loading import loading_fallback

# Reference loading_fallback to prevent unused import lint warning
_dummy_unused = loading_fallback


def index() -> rx.Component:
    return page_layout(landing_page())


def dashboard() -> rx.Component:
    return page_layout(dashboard_page())


def flashcards() -> rx.Component:
    return page_layout(flashcards_page())


def flashcard_detail() -> rx.Component:
    return page_layout(flashcard_detail_page())


def difficult() -> rx.Component:
    return page_layout(difficult_page())


def study() -> rx.Component:
    return page_layout(study_page())


def statistics() -> rx.Component:
    return page_layout(statistics_page())


def settings() -> rx.Component:
    return page_layout(settings_page())


app = rx.App(
    theme=rx.theme(appearance="light"),
)
app.theme = None
app.add_page(index, route="/")
app.add_page(dashboard, route="/dashboard")
app.add_page(flashcard_detail, route="/flashcards/[card_id]")
app.add_page(flashcards, route="/flashcards")
app.add_page(study, route="/study")
app.add_page(statistics, route="/statistics")
app.add_page(difficult, route="/difficult")
app.add_page(settings, route="/settings")