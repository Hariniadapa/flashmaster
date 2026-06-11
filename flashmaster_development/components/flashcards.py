import reflex as rx
from flashmaster_development.states.flashcard_state import FlashcardState, Flashcard


def category_badge(category: rx.Var | str) -> rx.Component:
    return rx.el.span(
        category,
        class_name="px-2.5 py-0.5 rounded-full bg-blue-100 dark:bg-blue-900/40 text-blue-700 dark:text-blue-300 text-xs font-semibold w-fit",
    )


def card_row(card: Flashcard) -> rx.Component:
    reviews = card["times_correct"] + card["times_wrong"]
    return rx.el.div(
        rx.el.div(
            category_badge(card["category"]),
            rx.el.div(
                rx.el.button(
                    rx.icon("eye", class_name="h-4 w-4"),
                    on_click=rx.redirect(f"/flashcards/{card['id']}"),
                    class_name="p-2 rounded-lg text-gray-500 hover:bg-blue-50 dark:hover:bg-gray-800 hover:text-blue-600 dark:hover:text-blue-400 transition-colors",
                    title="View",
                ),
                rx.el.button(
                    rx.icon("pencil", class_name="h-4 w-4"),
                    on_click=lambda: FlashcardState.open_edit_form(card["id"]),
                    class_name="p-2 rounded-lg text-gray-500 hover:bg-blue-50 dark:hover:bg-gray-800 hover:text-blue-600 dark:hover:text-blue-400 transition-colors",
                    title="Edit",
                ),
                rx.el.button(
                    rx.icon("trash-2", class_name="h-4 w-4"),
                    on_click=lambda: FlashcardState.confirm_delete(card["id"]),
                    class_name="p-2 rounded-lg text-gray-500 hover:bg-red-50 dark:hover:bg-red-950/30 hover:text-red-600 dark:hover:text-red-400 transition-colors",
                    title="Delete",
                ),
                class_name="flex items-center gap-1 ml-auto",
            ),
            class_name="flex items-center justify-between mb-3",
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
            rx.el.span(
                rx.icon("repeat", class_name="h-3.5 w-3.5 text-gray-500"),
                reviews.to_string(),
                class_name="flex items-center gap-1 text-xs text-gray-600 dark:text-gray-400 font-medium",
            ),
            class_name="flex items-center gap-4 mt-4 pt-4 border-t border-gray-100 dark:border-gray-800",
        ),
        class_name="p-5 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 hover:border-blue-300 dark:hover:border-blue-700 hover:shadow-sm transition-all",
    )


def flashcard_form_modal() -> rx.Component:
    return rx.cond(
        FlashcardState.show_form,
        rx.el.div(
            rx.el.div(
                on_click=FlashcardState.close_form,
                class_name="fixed inset-0 bg-black/50 z-40",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.h2(
                        rx.cond(
                            FlashcardState.edit_id != "",
                            "Edit flashcard",
                            "Add flashcard",
                        ),
                        class_name="text-xl font-bold text-gray-900 dark:text-white",
                    ),
                    rx.el.button(
                        rx.icon("x", class_name="h-5 w-5"),
                        on_click=FlashcardState.close_form,
                        class_name="p-2 rounded-lg text-gray-500 hover:bg-gray-100 dark:hover:bg-gray-800",
                    ),
                    class_name="flex items-center justify-between mb-6",
                ),
                rx.el.div(
                    rx.el.label(
                        "Question",
                        class_name="text-sm font-semibold text-gray-700 dark:text-gray-300 mb-1.5 block",
                    ),
                    rx.el.textarea(
                        placeholder="What is the time complexity of binary search?",
                        default_value=FlashcardState.form_question,
                        on_change=FlashcardState.set_form_question.debounce(
                            300
                        ),
                        rows=3,
                        class_name="w-full px-3 py-2 rounded-xl border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-900 dark:text-white focus:border-blue-500 focus:ring-2 focus:ring-blue-500 focus:outline-hidden",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label(
                        "Answer",
                        class_name="text-sm font-semibold text-gray-700 dark:text-gray-300 mb-1.5 block",
                    ),
                    rx.el.textarea(
                        placeholder="O(log n) - it halves the search space each iteration.",
                        default_value=FlashcardState.form_answer,
                        on_change=FlashcardState.set_form_answer.debounce(300),
                        rows=4,
                        class_name="w-full px-3 py-2 rounded-xl border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-900 dark:text-white focus:border-blue-500 focus:ring-2 focus:ring-blue-500 focus:outline-hidden",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label(
                        "Category",
                        class_name="text-sm font-semibold text-gray-700 dark:text-gray-300 mb-1.5 block",
                    ),
                    rx.cond(
                        FlashcardState.form_use_custom,
                        rx.el.input(
                            placeholder="Enter custom category",
                            default_value=FlashcardState.form_custom_category,
                            on_change=FlashcardState.set_form_custom_category.debounce(
                                300
                            ),
                            class_name="w-full px-3 py-2 rounded-xl border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-900 dark:text-white focus:border-blue-500 focus:ring-2 focus:ring-blue-500 focus:outline-hidden",
                        ),
                        rx.el.div(
                            rx.el.select(
                                rx.foreach(
                                    FlashcardState.all_category_options,
                                    lambda c: rx.el.option(c, value=c),
                                ),
                                value=FlashcardState.form_category,
                                on_change=FlashcardState.set_form_category,
                                class_name="w-full px-3 py-2 rounded-xl border border-gray-300 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-900 dark:text-white appearance-none pr-10 focus:border-blue-500 focus:ring-2 focus:ring-blue-500 focus:outline-hidden",
                            ),
                            rx.icon(
                                "chevron-down",
                                class_name="absolute right-3 top-1/2 -translate-y-1/2 h-4 w-4 text-gray-500 pointer-events-none",
                            ),
                            class_name="relative",
                        ),
                    ),
                    rx.el.button(
                        rx.cond(
                            FlashcardState.form_use_custom,
                            "Use existing category",
                            "+ Add custom category",
                        ),
                        on_click=FlashcardState.toggle_use_custom,
                        type="button",
                        class_name="text-xs text-blue-600 dark:text-blue-400 hover:underline mt-2 font-semibold",
                    ),
                    class_name="mb-4",
                ),
                rx.cond(
                    FlashcardState.form_error != "",
                    rx.el.div(
                        rx.icon("triangle-alert", class_name="h-4 w-4"),
                        rx.el.span(
                            FlashcardState.form_error,
                            class_name="text-sm font-medium",
                        ),
                        class_name="flex items-center gap-2 p-3 rounded-xl bg-red-50 dark:bg-red-950/30 text-red-700 dark:text-red-400 mb-4",
                    ),
                    rx.el.div(),
                ),
                rx.el.div(
                    rx.el.button(
                        "Cancel",
                        on_click=FlashcardState.close_form,
                        type="button",
                        class_name="px-5 py-2.5 rounded-xl bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-sm font-semibold hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors",
                    ),
                    rx.el.button(
                        rx.icon("save", class_name="h-4 w-4"),
                        rx.cond(
                            FlashcardState.edit_id != "",
                            "Save changes",
                            "Create flashcard",
                        ),
                        on_click=FlashcardState.submit_form,
                        type="button",
                        class_name="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-sm font-semibold transition-colors",
                    ),
                    class_name="flex items-center justify-end gap-3",
                ),
                class_name="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-full max-w-lg bg-white dark:bg-gray-900 rounded-2xl border border-gray-200 dark:border-gray-800 p-6 z-50 max-h-[90vh] overflow-y-auto",
            ),
        ),
        rx.fragment(),
    )


def delete_confirm_modal() -> rx.Component:
    return rx.cond(
        FlashcardState.show_delete_confirm,
        rx.el.div(
            rx.el.div(
                on_click=FlashcardState.cancel_delete,
                class_name="fixed inset-0 bg-black/50 z-40",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "triangle-alert",
                        class_name="h-6 w-6 text-red-600 dark:text-red-400",
                    ),
                    class_name="h-12 w-12 rounded-full bg-red-100 dark:bg-red-950/40 flex items-center justify-center mb-4",
                ),
                rx.el.h2(
                    "Delete flashcard?",
                    class_name="text-lg font-bold text-gray-900 dark:text-white mb-2",
                ),
                rx.el.p(
                    "This action cannot be undone. The flashcard and its review history will be permanently removed.",
                    class_name="text-sm text-gray-600 dark:text-gray-400 mb-6",
                ),
                rx.el.div(
                    rx.el.button(
                        "Cancel",
                        on_click=FlashcardState.cancel_delete,
                        class_name="px-5 py-2.5 rounded-xl bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-sm font-semibold hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors",
                    ),
                    rx.el.button(
                        rx.icon("trash-2", class_name="h-4 w-4"),
                        "Delete",
                        on_click=FlashcardState.delete_card,
                        class_name="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-red-600 hover:bg-red-700 text-white text-sm font-semibold transition-colors",
                    ),
                    class_name="flex items-center justify-end gap-3",
                ),
                class_name="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-full max-w-md bg-white dark:bg-gray-900 rounded-2xl border border-gray-200 dark:border-gray-800 p-6 z-50",
            ),
        ),
        rx.fragment(),
    )


def flashcards_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h1(
                        "Flashcards",
                        class_name="text-3xl font-bold text-gray-900 dark:text-white",
                    ),
                    rx.el.p(
                        FlashcardState.total_cards.to_string()
                        + " total cards in your collection.",
                        class_name="text-gray-600 dark:text-gray-400 mt-1",
                    ),
                ),
                rx.el.button(
                    rx.icon("plus", class_name="h-4 w-4"),
                    "Add flashcard",
                    on_click=FlashcardState.open_add_form,
                    class_name="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-sm font-semibold transition-colors shadow-sm",
                ),
                class_name="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "search",
                        class_name="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-gray-400",
                    ),
                    rx.el.input(
                        placeholder="Search by question, answer, or category...",
                        default_value=FlashcardState.search_query,
                        on_change=FlashcardState.set_search_query.debounce(300),
                        class_name="w-full pl-10 pr-3 py-2.5 rounded-xl border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-900 text-gray-900 dark:text-white text-sm focus:border-blue-500 focus:ring-2 focus:ring-blue-500 focus:outline-hidden",
                    ),
                    class_name="relative flex-1",
                ),
                rx.el.div(
                    rx.el.select(
                        rx.foreach(
                            FlashcardState.filter_options,
                            lambda c: rx.el.option(c, value=c),
                        ),
                        value=FlashcardState.filter_category,
                        on_change=FlashcardState.set_filter_category,
                        class_name="px-3 py-2.5 pr-10 rounded-xl border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-900 text-gray-900 dark:text-white text-sm appearance-none focus:border-blue-500 focus:ring-2 focus:ring-blue-500 focus:outline-hidden",
                    ),
                    rx.icon(
                        "chevron-down",
                        class_name="absolute right-3 top-1/2 -translate-y-1/2 h-4 w-4 text-gray-500 pointer-events-none",
                    ),
                    class_name="relative",
                ),
                rx.el.div(
                    rx.el.select(
                        rx.el.option("Newest first", value="newest"),
                        rx.el.option("Oldest first", value="oldest"),
                        rx.el.option("Category", value="category"),
                        rx.el.option("Most reviewed", value="most_reviewed"),
                        rx.el.option("Hardest first", value="hardest"),
                        value=FlashcardState.sort_by,
                        on_change=FlashcardState.set_sort_by,
                        class_name="px-3 py-2.5 pr-10 rounded-xl border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-900 text-gray-900 dark:text-white text-sm appearance-none focus:border-blue-500 focus:ring-2 focus:ring-blue-500 focus:outline-hidden",
                    ),
                    rx.icon(
                        "arrow-down-up",
                        class_name="absolute right-3 top-1/2 -translate-y-1/2 h-4 w-4 text-gray-500 pointer-events-none",
                    ),
                    class_name="relative",
                ),
                class_name="flex flex-col sm:flex-row gap-3 mb-6",
            ),
            rx.cond(
                FlashcardState.filtered_cards.length() > 0,
                rx.el.div(
                    rx.foreach(FlashcardState.filtered_cards, card_row),
                    class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.icon("layers", class_name="h-8 w-8 text-gray-400"),
                        class_name="h-16 w-16 rounded-2xl bg-gray-100 dark:bg-gray-800 flex items-center justify-center mx-auto mb-4",
                    ),
                    rx.el.h3(
                        "No flashcards found",
                        class_name="text-lg font-bold text-gray-900 dark:text-white mb-1",
                    ),
                    rx.el.p(
                        "Try adjusting your search or filters, or create a new flashcard.",
                        class_name="text-sm text-gray-600 dark:text-gray-400 mb-4",
                    ),
                    rx.el.button(
                        rx.icon("plus", class_name="h-4 w-4"),
                        "Add your first card",
                        on_click=FlashcardState.open_add_form,
                        class_name="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-sm font-semibold transition-colors",
                    ),
                    class_name="text-center py-16 rounded-2xl bg-white dark:bg-gray-900 border border-dashed border-gray-300 dark:border-gray-700",
                ),
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 w-full min-w-0",
        ),
        flashcard_form_modal(),
        delete_confirm_modal(),
    )