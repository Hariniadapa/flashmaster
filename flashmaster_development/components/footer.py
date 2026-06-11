import reflex as rx


def footer_link(label: str, href: str) -> rx.Component:
    return rx.el.a(
        label,
        href=href,
        class_name="text-sm text-gray-600 dark:text-gray-400 hover:text-blue-600 dark:hover:text-blue-400 transition-colors",
    )


def footer() -> rx.Component:
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.icon(
                                "brain-circuit", class_name="h-5 w-5 text-white"
                            ),
                            class_name="h-8 w-8 rounded-lg bg-gradient-to-br from-blue-500 to-blue-700 flex items-center justify-center",
                        ),
                        rx.el.span(
                            "FlashMaster",
                            class_name="text-base font-bold text-gray-900 dark:text-white",
                        ),
                        class_name="flex items-center gap-2 mb-3",
                    ),
                    rx.el.p(
                        "The smartest way to master computer science fundamentals for placements.",
                        class_name="text-sm text-gray-600 dark:text-gray-400 max-w-xs",
                    ),
                    class_name="md:col-span-2",
                ),
                rx.el.div(
                    rx.el.h4(
                        "Product",
                        class_name="text-sm font-semibold text-gray-900 dark:text-white mb-3",
                    ),
                    rx.el.div(
                        footer_link("Dashboard", "/dashboard"),
                        footer_link("Flashcards", "/flashcards"),
                        footer_link("Study Mode", "/study"),
                        footer_link("Statistics", "/statistics"),
                        class_name="flex flex-col gap-2",
                    ),
                ),
                rx.el.div(
                    rx.el.h4(
                        "Resources",
                        class_name="text-sm font-semibold text-gray-900 dark:text-white mb-3",
                    ),
                    rx.el.div(
                        footer_link("Difficult Cards", "/difficult"),
                        footer_link("Settings", "/settings"),
                        class_name="flex flex-col gap-2",
                    ),
                ),
                class_name="grid grid-cols-2 md:grid-cols-4 gap-8",
            ),
            rx.el.div(
                rx.el.p(
                    "© 2024 FlashMaster. Built for placement success.",
                    class_name="text-xs text-gray-500 dark:text-gray-500",
                ),
                class_name="mt-8 pt-6 border-t border-gray-200 dark:border-gray-800",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12",
        ),
        class_name="bg-gray-50 dark:bg-gray-900 border-t border-gray-200 dark:border-gray-800",
    )