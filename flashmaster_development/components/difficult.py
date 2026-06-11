import reflex as rx
from flashmaster_development.states.flashcard_state import FlashcardState, Flashcard


def difficult_card_row(card: Flashcard) -> rx.Component:
    diff = card["times_wrong"] - card["times_correct"]
    return rx.el.div(
        rx.el.div(
            rx.el.span(
                card["category"],
                class_name="px-2.5 py-0.5 rounded-full bg-red-100 dark:bg-red-950/40 text-red-700 dark:text-red-400 text-xs font-semibold w-fit",
            ),
            rx.el.span(
                rx.icon("flame", class_name="h-3.5 w-3.5"),
                f"+{diff} wrong",
                class_name="inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-orange-100 dark:bg-orange-950/40 text-orange-700 dark:text-orange-400 text-xs font-semibold ml-2",
            ),
            class_name="flex items-center mb-3",
        ),
        rx.el.a(
            rx.el.h3(
                card["question"],
                class_name="text-base font-semibold text-gray-900 dark:text-white line-clamp-2 mb-2 hover:text-blue-600 dark:hover:text-blue-400 transition-colors",
            ),
            rx.el.p(
                card["answer"],
                class_name="text-sm text-gray-600 dark:text-gray-400 line-clamp-2",
            ),
            href=f"/flashcards/{card['id']}",
        ),
        rx.el.div(
            rx.el.span(
                rx.icon(
                    "check",
                    class_name="h-3.5 w-3.5 text-green-600 dark:text-green-400",
                ),
                card["times_correct"].to_string(),
                class_name="flex items-center gap-1 text-xs text-gray-600 dark:text-gray-400 font-medium",
            ),
            rx.el.span(
                rx.icon(
                    "x", class_name="h-3.5 w-3.5 text-red-600 dark:text-red-400"
                ),
                card["times_wrong"].to_string(),
                class_name="flex items-center gap-1 text-xs text-gray-600 dark:text-gray-400 font-medium",
            ),
            rx.el.div(
                rx.el.button(
                    rx.icon("rotate-ccw", class_name="h-3.5 w-3.5"),
                    "Reset",
                    on_click=lambda: FlashcardState.reset_card_stats(
                        card["id"]
                    ),
                    class_name="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-xs font-semibold hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors",
                ),
                rx.el.a(
                    rx.icon("graduation-cap", class_name="h-3.5 w-3.5"),
                    "Review",
                    href=f"/flashcards/{card['id']}",
                    class_name="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-blue-600 hover:bg-blue-700 text-white text-xs font-semibold transition-colors",
                ),
                class_name="flex items-center gap-2 ml-auto",
            ),
            class_name="flex items-center gap-4 mt-4 pt-4 border-t border-gray-100 dark:border-gray-800",
        ),
        class_name="p-5 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 hover:border-red-300 dark:hover:border-red-800 hover:shadow-sm transition-all",
    )


def difficult_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "flame",
                        class_name="h-6 w-6 text-red-600 dark:text-red-400",
                    ),
                    class_name="h-12 w-12 rounded-xl bg-red-100 dark:bg-red-950/40 flex items-center justify-center mb-4",
                ),
                rx.el.h1(
                    "Difficult cards",
                    class_name="text-3xl font-bold text-gray-900 dark:text-white mb-1",
                ),
                rx.el.p(
                    "Cards where you've answered wrong more often than right. Focus your effort here.",
                    class_name="text-gray-600 dark:text-gray-400",
                ),
                class_name="mb-8",
            ),
            rx.cond(
                FlashcardState.difficult_cards.length() > 0,
                rx.el.div(
                    rx.el.div(
                        rx.el.span(
                            FlashcardState.difficult_count.to_string()
                            + " cards need your attention",
                            class_name="text-sm font-semibold text-red-700 dark:text-red-400",
                        ),
                        class_name="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-red-50 dark:bg-red-950/30 border border-red-200 dark:border-red-900 mb-6",
                    ),
                    rx.el.div(
                        rx.foreach(
                            FlashcardState.difficult_cards, difficult_card_row
                        ),
                        class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4",
                    ),
                ),
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "party-popper",
                            class_name="h-8 w-8 text-green-600 dark:text-green-400",
                        ),
                        class_name="h-16 w-16 rounded-2xl bg-green-100 dark:bg-green-950/40 flex items-center justify-center mx-auto mb-4",
                    ),
                    rx.el.h2(
                        "No difficult cards yet!",
                        class_name="text-lg font-bold text-gray-900 dark:text-white mb-1",
                    ),
                    rx.el.p(
                        "Either you're crushing it or you haven't reviewed enough yet. Keep studying!",
                        class_name="text-sm text-gray-600 dark:text-gray-400 mb-4",
                    ),
                    rx.el.a(
                        rx.icon("graduation-cap", class_name="h-4 w-4"),
                        "Start studying",
                        href="/study",
                        class_name="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-sm font-semibold transition-colors",
                    ),
                    class_name="text-center py-16 rounded-2xl bg-white dark:bg-gray-900 border border-dashed border-gray-300 dark:border-gray-700",
                ),
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10",
        ),
        rx.cond(
            FlashcardState.show_delete_confirm,
            rx.el.div(
                rx.el.div(
                    on_click=FlashcardState.cancel_delete,
                    class_name="fixed inset-0 bg-black/50 z-40",
                ),
                rx.el.div(
                    rx.el.h2(
                        "Delete flashcard?",
                        class_name="text-lg font-bold text-gray-900 dark:text-white mb-2",
                    ),
                    rx.el.p(
                        "This action cannot be undone.",
                        class_name="text-sm text-gray-600 dark:text-gray-400 mb-6",
                    ),
                    rx.el.div(
                        rx.el.button(
                            "Cancel",
                            on_click=FlashcardState.cancel_delete,
                            class_name="px-5 py-2.5 rounded-xl bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-sm font-semibold",
                        ),
                        rx.el.button(
                            "Delete",
                            on_click=FlashcardState.delete_card,
                            class_name="px-5 py-2.5 rounded-xl bg-red-600 hover:bg-red-700 text-white text-sm font-semibold",
                        ),
                        class_name="flex items-center justify-end gap-3",
                    ),
                    class_name="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-full max-w-md bg-white dark:bg-gray-900 rounded-2xl border border-gray-200 dark:border-gray-800 p-6 z-50",
                ),
            ),
            rx.fragment(),
        ),
    )