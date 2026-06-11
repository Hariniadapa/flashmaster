import reflex as rx
from flashmaster_development.states.flashcard_state import FlashcardState


def stat_pill(
    label: str, value: rx.Var | str, icon: str, color: str
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name=f"h-4 w-4 {color}"),
            class_name="h-9 w-9 rounded-lg bg-gray-50 dark:bg-gray-800 flex items-center justify-center",
        ),
        rx.el.div(
            rx.el.p(
                value,
                class_name="text-xl font-bold text-gray-900 dark:text-white",
            ),
            rx.el.p(
                label, class_name="text-xs text-gray-600 dark:text-gray-400"
            ),
        ),
        class_name="flex items-center gap-3 p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
    )


def flashcard_detail_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.a(
                rx.icon("arrow-left", class_name="h-4 w-4"),
                "Back to flashcards",
                href="/flashcards",
                class_name="inline-flex items-center gap-2 text-sm font-semibold text-gray-600 dark:text-gray-400 hover:text-blue-600 dark:hover:text-blue-400 mb-6 transition-colors",
            ),
            rx.cond(
                FlashcardState.selected_card_exists,
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.el.span(
                                FlashcardState.selected_card["category"],
                                class_name="px-2.5 py-0.5 rounded-full bg-blue-100 dark:bg-blue-900/40 text-blue-700 dark:text-blue-300 text-xs font-semibold w-fit",
                            ),
                            rx.el.div(
                                rx.el.button(
                                    rx.icon("pencil", class_name="h-4 w-4"),
                                    "Edit",
                                    on_click=lambda: (
                                        FlashcardState.open_edit_form(
                                            FlashcardState.selected_card["id"]
                                        )
                                    ),
                                    class_name="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-xs font-semibold hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors",
                                ),
                                rx.el.button(
                                    rx.icon("rotate-ccw", class_name="h-4 w-4"),
                                    "Reset stats",
                                    on_click=lambda: (
                                        FlashcardState.reset_card_stats(
                                            FlashcardState.selected_card["id"]
                                        )
                                    ),
                                    class_name="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-xs font-semibold hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors",
                                ),
                                rx.el.button(
                                    rx.icon("trash-2", class_name="h-4 w-4"),
                                    "Delete",
                                    on_click=lambda: (
                                        FlashcardState.confirm_delete(
                                            FlashcardState.selected_card["id"]
                                        )
                                    ),
                                    class_name="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-red-50 dark:bg-red-950/30 text-red-700 dark:text-red-400 border border-red-200 dark:border-red-900 text-xs font-semibold hover:bg-red-100 dark:hover:bg-red-950/50 transition-colors",
                                ),
                                class_name="flex items-center gap-2 ml-auto flex-wrap",
                            ),
                            class_name="flex items-start justify-between gap-4 mb-6 flex-wrap",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "Question",
                                class_name="text-xs font-bold text-gray-500 dark:text-gray-400 uppercase tracking-wide mb-2",
                            ),
                            rx.el.h1(
                                FlashcardState.selected_card["question"],
                                class_name="text-2xl font-bold text-gray-900 dark:text-white leading-relaxed",
                            ),
                            class_name="mb-6 pb-6 border-b border-gray-200 dark:border-gray-800",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "Answer",
                                class_name="text-xs font-bold text-gray-500 dark:text-gray-400 uppercase tracking-wide mb-2",
                            ),
                            rx.el.p(
                                FlashcardState.selected_card["answer"],
                                class_name="text-base text-gray-800 dark:text-gray-200 leading-relaxed whitespace-pre-line",
                            ),
                            class_name="mb-6",
                        ),
                        class_name="p-6 sm:p-8 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 mb-6",
                    ),
                    rx.el.h2(
                        "Review statistics",
                        class_name="text-lg font-semibold text-gray-900 dark:text-white mb-4",
                    ),
                    rx.el.div(
                        stat_pill(
                            "Correct",
                            FlashcardState.selected_card[
                                "times_correct"
                            ].to_string(),
                            "check",
                            "text-green-600 dark:text-green-400",
                        ),
                        stat_pill(
                            "Wrong",
                            FlashcardState.selected_card[
                                "times_wrong"
                            ].to_string(),
                            "x",
                            "text-red-600 dark:text-red-400",
                        ),
                        stat_pill(
                            "Total reviews",
                            FlashcardState.selected_card_reviews.to_string(),
                            "repeat",
                            "text-blue-600 dark:text-blue-400",
                        ),
                        stat_pill(
                            "Accuracy",
                            f"{FlashcardState.selected_card_accuracy:.1f}%",
                            "target",
                            "text-blue-600 dark:text-blue-400",
                        ),
                        class_name="grid grid-cols-2 lg:grid-cols-4 gap-3 mb-6",
                    ),
                    rx.el.div(
                        rx.el.a(
                            rx.icon("graduation-cap", class_name="h-4 w-4"),
                            "Study now",
                            href="/study",
                            class_name="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-sm font-semibold transition-colors",
                        ),
                        class_name="flex justify-center",
                    ),
                ),
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "file-question", class_name="h-8 w-8 text-gray-400"
                        ),
                        class_name="h-16 w-16 rounded-2xl bg-gray-100 dark:bg-gray-800 flex items-center justify-center mx-auto mb-4",
                    ),
                    rx.el.h2(
                        "Flashcard not found",
                        class_name="text-lg font-bold text-gray-900 dark:text-white mb-1",
                    ),
                    rx.el.p(
                        "This flashcard doesn't exist or has been deleted.",
                        class_name="text-sm text-gray-600 dark:text-gray-400 mb-4",
                    ),
                    rx.el.a(
                        "Browse flashcards",
                        href="/flashcards",
                        class_name="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-sm font-semibold transition-colors",
                    ),
                    class_name="text-center py-16 rounded-2xl bg-white dark:bg-gray-900 border border-dashed border-gray-300 dark:border-gray-700",
                ),
            ),
            class_name="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-10",
        ),
    )