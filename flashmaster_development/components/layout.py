import reflex as rx
from flashmaster_development.components.sidebar import (
    desktop_sidebar,
    mobile_topbar,
    mobile_drawer,
)
from flashmaster_development.components.footer import footer
from flashmaster_development.states.theme_state import ThemeState


def page_layout(content: rx.Component) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            desktop_sidebar(),
            rx.el.div(
                mobile_topbar(),
                rx.el.main(
                    content,
                    class_name="flex-1 w-full min-w-0 max-w-full overflow-x-hidden bg-gray-50 dark:bg-gray-950",
                ),
                footer(),
                class_name="flex flex-col flex-1 min-w-0 min-h-screen w-full overflow-x-hidden",
            ),
            mobile_drawer(),
            class_name="flex min-h-screen w-full max-w-full overflow-x-hidden bg-gray-50 dark:bg-gray-950 text-gray-900 dark:text-white font-['Inter']",
        ),
        class_name=rx.cond(
            ThemeState.dark_mode, "dark min-h-screen", "min-h-screen"
        ),
    )