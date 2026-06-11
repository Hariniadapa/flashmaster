import reflex as rx
from flashmaster_development.states.study_state import StudyState
from flashmaster_development.states.flashcard_state import FlashcardState


def keyboard_listener() -> rx.Component:
    return rx.el.input(
        on_key_down=StudyState.handle_key,
        auto_focus=True,
        default_value="",
        on_change=lambda _v: rx.noop(),
        class_name="absolute opacity-0 pointer-events-none w-px h-px",
        aria_hidden="true",
        tab_index=-1,
    )


def live_stat(label: str, value: rx.Var | str, color: str) -> rx.Component:
    return rx.el.div(
        rx.el.p(
            value,
            class_name=f"text-2xl font-bold {color}",
        ),
        rx.el.p(
            label,
            class_name="text-xs text-gray-600 dark:text-gray-400 font-medium",
        ),
        class_name="text-center px-3 py-2 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
    )


def category_chip(cat: rx.Var | str) -> rx.Component:
    is_selected = StudyState.selected_category == cat
    return rx.el.button(
        cat,
        on_click=lambda: StudyState.set_category(cat),
        class_name=rx.cond(
            is_selected,
            "px-4 py-2 rounded-xl bg-blue-600 text-white text-sm font-semibold transition-colors",
            "px-4 py-2 rounded-xl bg-white dark:bg-gray-900 text-gray-700 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-sm font-semibold hover:border-blue-400 dark:hover:border-blue-600 transition-colors",
        ),
    )


def study_setup() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "graduation-cap",
                    class_name="h-6 w-6 text-blue-600 dark:text-blue-400",
                ),
                class_name="h-12 w-12 rounded-xl bg-blue-100 dark:bg-blue-950/40 flex items-center justify-center mb-4",
            ),
            rx.el.h1(
                "Study Mode",
                class_name="text-3xl font-bold text-gray-900 dark:text-white mb-1",
            ),
            rx.el.p(
                "Choose a subject and start reviewing flashcards interactively.",
                class_name="text-gray-600 dark:text-gray-400 mb-8",
            ),
        ),
        rx.el.div(
            rx.el.h3(
                "Pick a category",
                class_name="text-sm font-bold text-gray-700 dark:text-gray-300 uppercase tracking-wide mb-3",
            ),
            rx.el.div(
                rx.foreach(StudyState.available_categories, category_chip),
                class_name="flex flex-wrap gap-2 mb-6",
            ),
            rx.el.div(
                rx.el.label(
                    rx.el.input(
                        type="checkbox",
                        checked=StudyState.shuffle,
                        on_change=StudyState.toggle_shuffle,
                        class_name="h-4 w-4 rounded border-gray-300 text-blue-600 focus:ring-blue-500",
                    ),
                    rx.el.span(
                        "Shuffle cards",
                        class_name="text-sm font-medium text-gray-700 dark:text-gray-300",
                    ),
                    class_name="flex items-center gap-2 cursor-pointer",
                ),
                class_name="mb-6",
            ),
            rx.el.button(
                rx.icon("play", class_name="h-4 w-4"),
                "Start studying",
                on_click=StudyState.start_session,
                class_name="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-sm font-semibold transition-colors shadow-sm",
            ),
            class_name="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
        ),
        class_name="max-w-3xl mx-auto",
    )


def study_active() -> rx.Component:
    return rx.el.div(
        keyboard_listener(),
        rx.el.div(
            live_stat(
                "Reviewed",
                StudyState.total_reviewed.to_string(),
                "text-blue-600 dark:text-blue-400",
            ),
            live_stat(
                "Correct",
                StudyState.correct_count.to_string(),
                "text-green-600 dark:text-green-400",
            ),
            live_stat(
                "Wrong",
                StudyState.wrong_count.to_string(),
                "text-red-600 dark:text-red-400",
            ),
            live_stat(
                "Accuracy",
                f"{StudyState.session_accuracy:.0f}%",
                "text-gray-900 dark:text-white",
            ),
            live_stat(
                "Streak",
                FlashcardState.streak_count.to_string() + "🔥",
                "text-orange-600 dark:text-orange-400",
            ),
            class_name="grid grid-cols-3 sm:grid-cols-5 gap-2 mb-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    f"Card {StudyState.current_index + 1} of ",
                    StudyState.total_in_session.to_string(),
                    class_name="text-sm font-semibold text-gray-700 dark:text-gray-300",
                ),
                rx.el.span(
                    "Space: flip · → correct · ← wrong",
                    class_name="hidden md:inline ml-3 text-xs text-gray-500 dark:text-gray-500",
                ),
                rx.el.button(
                    rx.icon("x", class_name="h-4 w-4"),
                    "End session",
                    on_click=StudyState.end_session,
                    class_name="ml-auto inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-xs font-semibold hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors",
                ),
                class_name="flex items-center mb-3",
            ),
            rx.el.div(
                rx.el.div(
                    class_name="h-full bg-blue-500 rounded-full transition-all duration-300",
                    style={"width": f"{StudyState.progress_percent}%"},
                ),
                class_name="h-2 w-full bg-gray-100 dark:bg-gray-800 rounded-full overflow-hidden",
            ),
            rx.el.div(
                rx.el.span(
                    rx.icon("check", class_name="h-3.5 w-3.5 text-green-600"),
                    StudyState.correct_count.to_string(),
                    " correct",
                    class_name="inline-flex items-center gap-1 text-xs font-medium text-gray-600 dark:text-gray-400",
                ),
                rx.el.span(
                    rx.icon("x", class_name="h-3.5 w-3.5 text-red-600"),
                    StudyState.wrong_count.to_string(),
                    " wrong",
                    class_name="inline-flex items-center gap-1 text-xs font-medium text-gray-600 dark:text-gray-400",
                ),
                rx.el.span(
                    rx.icon(
                        "skip-forward", class_name="h-3.5 w-3.5 text-gray-500"
                    ),
                    StudyState.skipped_count.to_string(),
                    " skipped",
                    class_name="inline-flex items-center gap-1 text-xs font-medium text-gray-600 dark:text-gray-400",
                ),
                class_name="flex items-center gap-4 mt-3",
            ),
            class_name="mb-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.el.span(
                                StudyState.current_card["category"],
                                class_name="px-2.5 py-0.5 rounded-full bg-blue-100 dark:bg-blue-900/40 text-blue-700 dark:text-blue-300 text-xs font-semibold w-fit",
                            ),
                            rx.el.span(
                                "Question",
                                class_name="ml-auto text-xs font-bold text-gray-500 dark:text-gray-400 uppercase tracking-wide",
                            ),
                            class_name="flex items-center mb-6",
                        ),
                        rx.el.h2(
                            StudyState.current_card["question"],
                            class_name="text-2xl font-bold text-gray-900 dark:text-white leading-relaxed",
                        ),
                        rx.el.p(
                            "Double-click the card (or press Space) to flip it",
                            class_name="text-xs text-gray-500 dark:text-gray-500 mt-6",
                        ),
                        class_name="absolute inset-0 p-6 sm:p-8 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 [backface-visibility:hidden] [-webkit-backface-visibility:hidden] overflow-auto",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.span(
                                StudyState.current_card["category"],
                                class_name="px-2.5 py-0.5 rounded-full bg-green-100 dark:bg-green-900/40 text-green-700 dark:text-green-300 text-xs font-semibold w-fit",
                            ),
                            rx.el.span(
                                "Answer",
                                class_name="ml-auto text-xs font-bold text-gray-500 dark:text-gray-400 uppercase tracking-wide",
                            ),
                            class_name="flex items-center mb-6",
                        ),
                        rx.el.p(
                            StudyState.current_card["answer"],
                            class_name="text-base text-gray-800 dark:text-gray-200 leading-relaxed whitespace-pre-line",
                        ),
                        class_name="absolute inset-0 p-6 sm:p-8 rounded-2xl bg-blue-50 dark:bg-blue-950/30 border border-blue-200 dark:border-blue-900 [backface-visibility:hidden] [-webkit-backface-visibility:hidden] [transform:rotateY(180deg)] overflow-auto",
                    ),
                    on_double_click=StudyState.toggle_flip,
                    class_name=rx.cond(
                        StudyState.show_answer,
                        "relative w-full h-full cursor-pointer transition-transform duration-700 ease-in-out [transform-style:preserve-3d] [transform:rotateY(180deg)]",
                        "relative w-full h-full cursor-pointer transition-transform duration-700 ease-in-out [transform-style:preserve-3d]",
                    ),
                ),
                class_name="relative w-full min-h-[320px] h-[320px] sm:h-[360px] [perspective:1500px]",
            ),
            rx.el.div(
                rx.cond(
                    StudyState.show_answer,
                    rx.el.div(
                        rx.el.button(
                            rx.icon("x", class_name="h-4 w-4"),
                            "Got it wrong",
                            rx.el.span(
                                "←",
                                class_name="hidden sm:inline ml-1 text-xs opacity-70",
                            ),
                            on_click=StudyState.mark_wrong,
                            class_name="flex-1 inline-flex items-center justify-center gap-2 px-5 py-3 rounded-xl bg-red-600 hover:bg-red-700 text-white text-sm font-semibold transition-colors",
                        ),
                        rx.el.button(
                            rx.icon("rotate-ccw", class_name="h-4 w-4"),
                            "Flip back",
                            on_click=StudyState.toggle_flip,
                            class_name="inline-flex items-center justify-center gap-2 px-5 py-3 rounded-xl bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-sm font-semibold hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors",
                        ),
                        rx.el.button(
                            rx.icon("check", class_name="h-4 w-4"),
                            "Got it right",
                            rx.el.span(
                                "→",
                                class_name="hidden sm:inline ml-1 text-xs opacity-70",
                            ),
                            on_click=StudyState.mark_correct,
                            class_name="flex-1 inline-flex items-center justify-center gap-2 px-5 py-3 rounded-xl bg-green-600 hover:bg-green-700 text-white text-sm font-semibold transition-colors",
                        ),
                        class_name="flex flex-col sm:flex-row gap-3",
                    ),
                    rx.el.button(
                        rx.icon("rotate-cw", class_name="h-4 w-4"),
                        "Flip card",
                        rx.el.span(
                            "(double-click or Space)",
                            class_name="hidden sm:inline text-xs opacity-70",
                        ),
                        on_click=StudyState.toggle_flip,
                        class_name="w-full inline-flex items-center justify-center gap-2 px-5 py-3 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-sm font-semibold transition-colors shadow-sm",
                    ),
                ),
                class_name="mt-4",
            ),
            class_name="mb-4",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("chevron-left", class_name="h-4 w-4"),
                "Previous",
                on_click=StudyState.previous_card,
                disabled=StudyState.current_index <= 0,
                class_name="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-white dark:bg-gray-900 text-gray-700 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-sm font-semibold hover:bg-gray-50 dark:hover:bg-gray-800 transition-colors disabled:opacity-40 disabled:cursor-not-allowed",
            ),
            rx.el.button(
                rx.icon("skip-forward", class_name="h-4 w-4"),
                "Skip",
                on_click=StudyState.skip_card,
                class_name="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-white dark:bg-gray-900 text-gray-700 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-sm font-semibold hover:bg-gray-50 dark:hover:bg-gray-800 transition-colors",
            ),
            rx.el.button(
                "Next",
                rx.icon("chevron-right", class_name="h-4 w-4"),
                on_click=StudyState.next_card,
                class_name="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-white dark:bg-gray-900 text-gray-700 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-sm font-semibold hover:bg-gray-50 dark:hover:bg-gray-800 transition-colors ml-auto",
            ),
            class_name="flex items-center gap-2",
        ),
        class_name="max-w-3xl mx-auto",
    )


def study_complete() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "party-popper",
                    class_name="h-8 w-8 text-green-600 dark:text-green-400",
                ),
                class_name="h-16 w-16 rounded-2xl bg-green-100 dark:bg-green-950/40 flex items-center justify-center mx-auto mb-4",
            ),
            rx.el.h2(
                "Session complete!",
                class_name="text-2xl font-bold text-gray-900 dark:text-white text-center mb-1",
            ),
            rx.el.p(
                "Great work. Here's how you did:",
                class_name="text-gray-600 dark:text-gray-400 text-center mb-8",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        StudyState.correct_count.to_string(),
                        class_name="text-3xl font-bold text-green-600 dark:text-green-400",
                    ),
                    rx.el.p(
                        "Correct",
                        class_name="text-xs text-gray-600 dark:text-gray-400 font-medium",
                    ),
                    class_name="text-center p-4 rounded-xl bg-green-50 dark:bg-green-950/20 border border-green-200 dark:border-green-900",
                ),
                rx.el.div(
                    rx.el.p(
                        StudyState.wrong_count.to_string(),
                        class_name="text-3xl font-bold text-red-600 dark:text-red-400",
                    ),
                    rx.el.p(
                        "Wrong",
                        class_name="text-xs text-gray-600 dark:text-gray-400 font-medium",
                    ),
                    class_name="text-center p-4 rounded-xl bg-red-50 dark:bg-red-950/20 border border-red-200 dark:border-red-900",
                ),
                rx.el.div(
                    rx.el.p(
                        StudyState.skipped_count.to_string(),
                        class_name="text-3xl font-bold text-gray-700 dark:text-gray-300",
                    ),
                    rx.el.p(
                        "Skipped",
                        class_name="text-xs text-gray-600 dark:text-gray-400 font-medium",
                    ),
                    class_name="text-center p-4 rounded-xl bg-gray-50 dark:bg-gray-800 border border-gray-200 dark:border-gray-700",
                ),
                rx.el.div(
                    rx.el.p(
                        f"{StudyState.session_accuracy:.0f}%",
                        class_name="text-3xl font-bold text-blue-600 dark:text-blue-400",
                    ),
                    rx.el.p(
                        "Accuracy",
                        class_name="text-xs text-gray-600 dark:text-gray-400 font-medium",
                    ),
                    class_name="text-center p-4 rounded-xl bg-blue-50 dark:bg-blue-950/20 border border-blue-200 dark:border-blue-900",
                ),
                class_name="grid grid-cols-2 sm:grid-cols-4 gap-3 mb-6",
            ),
            rx.el.div(
                rx.el.button(
                    rx.icon("rotate-ccw", class_name="h-4 w-4"),
                    "Study again",
                    on_click=StudyState.restart_session,
                    class_name="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-sm font-semibold transition-colors",
                ),
                rx.el.button(
                    "Choose category",
                    on_click=StudyState.end_session,
                    class_name="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-white dark:bg-gray-900 text-gray-700 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-sm font-semibold hover:bg-gray-50 dark:hover:bg-gray-800 transition-colors",
                ),
                rx.el.a(
                    "View statistics",
                    rx.icon("arrow-right", class_name="h-4 w-4"),
                    href="/statistics",
                    class_name="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-white dark:bg-gray-900 text-gray-700 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-sm font-semibold hover:bg-gray-50 dark:hover:bg-gray-800 transition-colors",
                ),
                class_name="flex flex-col sm:flex-row items-center justify-center gap-3",
            ),
            class_name="p-8 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
        ),
        class_name="max-w-2xl mx-auto",
    )


def study_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.cond(
                StudyState.session_started,
                rx.cond(
                    StudyState.is_session_complete,
                    study_complete(),
                    study_active(),
                ),
                study_setup(),
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10",
        ),
    )