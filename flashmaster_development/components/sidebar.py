import reflex as rx
from flashmaster_development.states.nav_state import NavState
from flashmaster_development.states.theme_state import ThemeState


NAV_ITEMS: list[dict[str, str]] = [
    {"label": "Home", "href": "/", "icon": "house"},
    {"label": "Dashboard", "href": "/dashboard", "icon": "layout-dashboard"},
    {"label": "Flashcards", "href": "/flashcards", "icon": "layers"},
    {"label": "Study", "href": "/study", "icon": "graduation-cap"},
    {"label": "Difficult", "href": "/difficult", "icon": "flame"},
    {"label": "Statistics", "href": "/statistics", "icon": "chart-bar"},
    {"label": "Settings", "href": "/settings", "icon": "settings"},
]


def _nav_item(item: dict[str, str], on_click=None) -> rx.Component:
    return rx.el.a(
        rx.icon(item["icon"], class_name="h-4 w-4 shrink-0"),
        rx.el.span(item["label"], class_name="text-sm font-medium"),
        href=item["href"],
        on_click=on_click,
        class_name="flex items-center gap-3 px-3 py-2.5 rounded-lg text-gray-700 dark:text-gray-300 hover:bg-blue-50 dark:hover:bg-gray-800 hover:text-blue-700 dark:hover:text-blue-400 transition-colors",
    )


def _brand() -> rx.Component:
    return rx.el.a(
        rx.el.div(
            rx.icon("brain-circuit", class_name="h-5 w-5 text-white"),
            class_name="h-9 w-9 rounded-xl bg-gradient-to-br from-blue-500 to-blue-700 flex items-center justify-center shrink-0",
        ),
        rx.el.div(
            rx.el.p(
                "FlashMaster",
                class_name="text-base font-bold text-gray-900 dark:text-white leading-tight",
            ),
            rx.el.p(
                "Placement prep",
                class_name="text-[11px] text-gray-500 dark:text-gray-400 font-medium",
            ),
        ),
        href="/",
        class_name="flex items-center gap-3 px-2 py-1",
    )


def _theme_toggle() -> rx.Component:
    return rx.el.button(
        rx.cond(
            ThemeState.dark_mode,
            rx.icon("sun", class_name="h-4 w-4"),
            rx.icon("moon", class_name="h-4 w-4"),
        ),
        rx.el.span(
            rx.cond(ThemeState.dark_mode, "Light mode", "Dark mode"),
            class_name="text-sm font-medium",
        ),
        on_click=ThemeState.toggle_dark_mode,
        class_name="w-full flex items-center gap-3 px-3 py-2.5 rounded-lg text-gray-700 dark:text-gray-300 hover:bg-blue-50 dark:hover:bg-gray-800 hover:text-blue-700 dark:hover:text-blue-400 transition-colors",
    )


def desktop_sidebar() -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            _brand(),
            class_name="px-3 pt-5 pb-4 border-b border-gray-200 dark:border-gray-800",
        ),
        rx.el.nav(
            rx.foreach(NAV_ITEMS, lambda i: _nav_item(i)),
            class_name="flex flex-col gap-1 p-3 flex-1 overflow-y-auto",
        ),
        rx.el.div(
            _theme_toggle(),
            rx.el.a(
                rx.icon("rocket", class_name="h-4 w-4"),
                rx.el.span(
                    "Start Studying",
                    class_name="text-sm font-semibold",
                ),
                href="/study",
                class_name="mt-2 w-full flex items-center justify-center gap-2 px-3 py-2.5 rounded-lg bg-blue-600 hover:bg-blue-700 text-white transition-colors",
            ),
            class_name="p-3 border-t border-gray-200 dark:border-gray-800",
        ),
        class_name="hidden lg:flex flex-col w-64 h-screen sticky top-0 bg-white dark:bg-gray-950 border-r border-gray-200 dark:border-gray-800 shrink-0",
    )


def mobile_topbar() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.button(
                rx.icon("menu", class_name="h-5 w-5"),
                on_click=NavState.open_mobile,
                class_name="lg:hidden p-2 rounded-lg text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-800",
                aria_label="Open menu",
            ),
            rx.el.a(
                rx.el.div(
                    rx.icon("brain-circuit", class_name="h-4 w-4 text-white"),
                    class_name="h-7 w-7 rounded-lg bg-gradient-to-br from-blue-500 to-blue-700 flex items-center justify-center",
                ),
                rx.el.span(
                    "FlashMaster",
                    class_name="text-sm font-bold text-gray-900 dark:text-white",
                ),
                href="/",
                class_name="flex items-center gap-2 lg:hidden",
            ),
            rx.el.button(
                rx.cond(
                    ThemeState.dark_mode,
                    rx.icon("sun", class_name="h-4 w-4"),
                    rx.icon("moon", class_name="h-4 w-4"),
                ),
                on_click=ThemeState.toggle_dark_mode,
                class_name="lg:hidden ml-auto p-2 rounded-lg text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-800",
                aria_label="Toggle theme",
            ),
            class_name="flex items-center gap-2 h-14 px-4 max-w-full",
        ),
        class_name="lg:hidden sticky top-0 z-30 w-full bg-white/90 dark:bg-gray-950/90 backdrop-blur-md border-b border-gray-200 dark:border-gray-800",
    )


def mobile_drawer() -> rx.Component:
    return rx.cond(
        NavState.mobile_open,
        rx.el.div(
            rx.el.div(
                on_click=NavState.close_mobile,
                class_name="fixed inset-0 bg-black/50 z-40 lg:hidden",
            ),
            rx.el.aside(
                rx.el.div(
                    _brand(),
                    rx.el.button(
                        rx.icon("x", class_name="h-5 w-5"),
                        on_click=NavState.close_mobile,
                        class_name="ml-auto p-2 rounded-lg text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-800",
                        aria_label="Close menu",
                    ),
                    class_name="flex items-center gap-2 px-3 pt-4 pb-3 border-b border-gray-200 dark:border-gray-800",
                ),
                rx.el.nav(
                    rx.foreach(
                        NAV_ITEMS,
                        lambda i: _nav_item(i, on_click=NavState.close_mobile),
                    ),
                    class_name="flex flex-col gap-1 p-3 flex-1 overflow-y-auto",
                ),
                rx.el.div(
                    _theme_toggle(),
                    class_name="p-3 border-t border-gray-200 dark:border-gray-800",
                ),
                class_name="fixed top-0 left-0 h-screen w-72 max-w-[85vw] bg-white dark:bg-gray-950 z-50 flex flex-col lg:hidden shadow-xl",
            ),
        ),
        rx.fragment(),
    )