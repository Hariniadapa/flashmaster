import reflex as rx


def _shimmer_block(class_name: str) -> rx.Component:
    return rx.el.div(
        class_name=f"animate-pulse bg-gray-200 dark:bg-gray-800 rounded-xl {class_name}"
    )


def _skeleton_card() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            class_name="h-10 w-10 rounded-lg bg-blue-100 dark:bg-blue-950/40 animate-pulse mb-4",
        ),
        _shimmer_block("h-6 w-24 mb-2"),
        _shimmer_block("h-4 w-32"),
        class_name="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
    )


def loading_fallback() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "brain-circuit",
                            class_name="h-6 w-6 text-white",
                        ),
                        class_name="h-11 w-11 rounded-xl bg-gradient-to-br from-blue-500 to-blue-700 flex items-center justify-center shrink-0 shadow-sm",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "FlashMaster",
                            class_name="text-base font-bold text-gray-900 dark:text-white leading-tight",
                        ),
                        rx.el.p(
                            "Loading your study session…",
                            class_name="text-xs text-gray-500 dark:text-gray-400 font-medium",
                        ),
                    ),
                    rx.el.div(
                        rx.el.div(
                            class_name="h-2.5 w-2.5 rounded-full bg-blue-500 animate-bounce",
                            style={"animationDelay": "0ms"},
                        ),
                        rx.el.div(
                            class_name="h-2.5 w-2.5 rounded-full bg-blue-500 animate-bounce",
                            style={"animationDelay": "150ms"},
                        ),
                        rx.el.div(
                            class_name="h-2.5 w-2.5 rounded-full bg-blue-500 animate-bounce",
                            style={"animationDelay": "300ms"},
                        ),
                        class_name="ml-auto flex items-center gap-1.5",
                    ),
                    class_name="flex items-center gap-3 p-5 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 mb-6",
                ),
                rx.el.div(
                    _skeleton_card(),
                    _skeleton_card(),
                    _skeleton_card(),
                    _skeleton_card(),
                    class_name="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-6",
                ),
                rx.el.div(
                    rx.el.div(
                        _shimmer_block("h-5 w-40 mb-4"),
                        _shimmer_block("h-3 w-full mb-2"),
                        _shimmer_block("h-3 w-5/6 mb-2"),
                        _shimmer_block("h-3 w-4/6"),
                        class_name="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
                    ),
                    rx.el.div(
                        _shimmer_block("h-5 w-32 mb-4"),
                        _shimmer_block("h-3 w-full mb-2"),
                        _shimmer_block("h-3 w-5/6 mb-2"),
                        _shimmer_block("h-3 w-3/6"),
                        class_name="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
                    ),
                    class_name="grid grid-cols-1 lg:grid-cols-2 gap-4",
                ),
                class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 w-full",
            ),
            class_name="min-h-screen w-full bg-gray-50 dark:bg-gray-950 text-gray-900 dark:text-white font-['Inter']",
        ),
        class_name="min-h-screen w-full",
    )