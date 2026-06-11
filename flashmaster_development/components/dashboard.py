import reflex as rx
from flashmaster_development.states.flashcard_state import FlashcardState, CategoryStat, Flashcard
from flashmaster_development.states.study_state import StudyState


SUBJECT_META: dict[str, dict[str, str]] = {
    "DSA": {"icon": "binary", "color": "from-blue-500 to-indigo-600"},
    "OS": {"icon": "cpu", "color": "from-purple-500 to-pink-600"},
    "DBMS": {"icon": "database", "color": "from-emerald-500 to-teal-600"},
    "CN": {"icon": "network", "color": "from-orange-500 to-red-600"},
    "OOP": {"icon": "boxes", "color": "from-amber-500 to-yellow-600"},
    "Java": {"icon": "coffee", "color": "from-red-500 to-rose-600"},
    "Python": {"icon": "code", "color": "from-sky-500 to-cyan-600"},
}


def achievement_badge(ach) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.match(
                ach["icon"].to(str),
                ("flame", rx.icon("flame", class_name="h-4 w-4")),
                ("trophy", rx.icon("trophy", class_name="h-4 w-4")),
                ("target", rx.icon("target", class_name="h-4 w-4")),
                (
                    "graduation-cap",
                    rx.icon("graduation-cap", class_name="h-4 w-4"),
                ),
                ("star", rx.icon("star", class_name="h-4 w-4")),
                ("zap", rx.icon("zap", class_name="h-4 w-4")),
                rx.icon("award", class_name="h-4 w-4"),
            ),
            class_name=rx.cond(
                ach["unlocked"].to(bool),
                "h-9 w-9 rounded-lg bg-yellow-100 dark:bg-yellow-950/40 text-yellow-700 dark:text-yellow-400 flex items-center justify-center shrink-0",
                "h-9 w-9 rounded-lg bg-gray-100 dark:bg-gray-800 text-gray-400 dark:text-gray-600 flex items-center justify-center shrink-0",
            ),
        ),
        rx.el.div(
            rx.el.p(
                ach["label"],
                class_name=rx.cond(
                    ach["unlocked"].to(bool),
                    "text-sm font-bold text-gray-900 dark:text-white",
                    "text-sm font-bold text-gray-500 dark:text-gray-500",
                ),
            ),
            rx.el.p(
                ach["description"],
                class_name="text-xs text-gray-500 dark:text-gray-400",
            ),
            class_name="flex-1 min-w-0",
        ),
        rx.cond(
            ach["unlocked"].to(bool),
            rx.icon(
                "circle-check",
                class_name="h-4 w-4 text-green-600 dark:text-green-400 ml-auto shrink-0",
            ),
            rx.icon(
                "lock",
                class_name="h-4 w-4 text-gray-400 dark:text-gray-600 ml-auto shrink-0",
            ),
        ),
        class_name="flex items-center gap-3 p-3 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
    )


def subject_card(stat: CategoryStat) -> rx.Component:
    from flashmaster_development.states.study_state import StudyState as _SS

    cat = stat["category"]
    reviews = stat["correct"] + stat["wrong"]
    progress = rx.cond(
        stat["total"] > 0,
        (reviews * 100 / (stat["total"] * 2)).to(float),
        0.0,
    )
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.match(
                    cat,
                    ("DSA", rx.icon("binary", class_name="h-5 w-5 text-white")),
                    ("OS", rx.icon("cpu", class_name="h-5 w-5 text-white")),
                    (
                        "DBMS",
                        rx.icon("database", class_name="h-5 w-5 text-white"),
                    ),
                    ("CN", rx.icon("network", class_name="h-5 w-5 text-white")),
                    ("OOP", rx.icon("boxes", class_name="h-5 w-5 text-white")),
                    (
                        "Java",
                        rx.icon("coffee", class_name="h-5 w-5 text-white"),
                    ),
                    (
                        "Python",
                        rx.icon("code", class_name="h-5 w-5 text-white"),
                    ),
                    rx.icon("book", class_name="h-5 w-5 text-white"),
                ),
                class_name=rx.match(
                    cat,
                    (
                        "DSA",
                        "h-10 w-10 rounded-lg bg-gradient-to-br from-blue-500 to-indigo-600 flex items-center justify-center shrink-0",
                    ),
                    (
                        "OS",
                        "h-10 w-10 rounded-lg bg-gradient-to-br from-purple-500 to-pink-600 flex items-center justify-center shrink-0",
                    ),
                    (
                        "DBMS",
                        "h-10 w-10 rounded-lg bg-gradient-to-br from-emerald-500 to-teal-600 flex items-center justify-center shrink-0",
                    ),
                    (
                        "CN",
                        "h-10 w-10 rounded-lg bg-gradient-to-br from-orange-500 to-red-600 flex items-center justify-center shrink-0",
                    ),
                    (
                        "OOP",
                        "h-10 w-10 rounded-lg bg-gradient-to-br from-amber-500 to-yellow-600 flex items-center justify-center shrink-0",
                    ),
                    (
                        "Java",
                        "h-10 w-10 rounded-lg bg-gradient-to-br from-red-500 to-rose-600 flex items-center justify-center shrink-0",
                    ),
                    (
                        "Python",
                        "h-10 w-10 rounded-lg bg-gradient-to-br from-sky-500 to-cyan-600 flex items-center justify-center shrink-0",
                    ),
                    "h-10 w-10 rounded-lg bg-gradient-to-br from-gray-500 to-gray-700 flex items-center justify-center shrink-0",
                ),
            ),
            rx.el.div(
                rx.el.p(
                    cat,
                    class_name="text-base font-bold text-gray-900 dark:text-white",
                ),
                rx.el.p(
                    stat["total"].to_string()
                    + " cards · "
                    + reviews.to_string()
                    + " reviewed",
                    class_name="text-xs text-gray-500 dark:text-gray-400 mt-0.5",
                ),
            ),
            rx.cond(
                (stat["accuracy"] < 60) & (reviews > 0),
                rx.el.span(
                    rx.icon("triangle-alert", class_name="h-3 w-3"),
                    "Weak",
                    class_name="ml-auto inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-red-100 dark:bg-red-950/40 text-red-700 dark:text-red-400 text-[10px] font-bold uppercase",
                ),
                rx.cond(
                    stat["accuracy"] >= 70,
                    rx.el.span(
                        rx.icon("check", class_name="h-3 w-3"),
                        "Strong",
                        class_name="ml-auto inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-green-100 dark:bg-green-950/40 text-green-700 dark:text-green-400 text-[10px] font-bold uppercase",
                    ),
                    rx.fragment(),
                ),
            ),
            class_name="flex items-center gap-3 mb-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    "Accuracy",
                    class_name="text-xs font-medium text-gray-500 dark:text-gray-400",
                ),
                rx.el.span(
                    f"{stat['accuracy']:.0f}%",
                    class_name=rx.cond(
                        stat["accuracy"] >= 70,
                        "text-xs font-bold text-green-600 dark:text-green-400 ml-auto",
                        rx.cond(
                            stat["accuracy"] >= 40,
                            "text-xs font-bold text-yellow-600 dark:text-yellow-400 ml-auto",
                            "text-xs font-bold text-red-600 dark:text-red-400 ml-auto",
                        ),
                    ),
                ),
                class_name="flex items-center mb-1.5",
            ),
            rx.el.div(
                rx.el.div(
                    class_name=rx.cond(
                        stat["accuracy"] >= 70,
                        "h-full bg-green-500 rounded-full",
                        rx.cond(
                            stat["accuracy"] >= 40,
                            "h-full bg-yellow-500 rounded-full",
                            "h-full bg-red-500 rounded-full",
                        ),
                    ),
                    style={"width": f"{stat['accuracy']}%"},
                ),
                class_name="h-1.5 w-full bg-gray-100 dark:bg-gray-800 rounded-full overflow-hidden",
            ),
            class_name="mb-3",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    "Coverage",
                    class_name="text-xs font-medium text-gray-500 dark:text-gray-400",
                ),
                rx.el.span(
                    f"{progress:.0f}%",
                    class_name="text-xs font-bold text-blue-600 dark:text-blue-400 ml-auto",
                ),
                class_name="flex items-center mb-1.5",
            ),
            rx.el.div(
                rx.el.div(
                    class_name="h-full bg-blue-500 rounded-full",
                    style={"width": f"{progress}%"},
                ),
                class_name="h-1.5 w-full bg-gray-100 dark:bg-gray-800 rounded-full overflow-hidden",
            ),
            class_name="mb-4",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("graduation-cap", class_name="h-3.5 w-3.5"),
                "Study",
                on_click=lambda: _SS.start_subject_session(cat),
                class_name="flex-1 inline-flex items-center justify-center gap-1.5 px-3 py-2 rounded-lg bg-blue-600 hover:bg-blue-700 text-white text-xs font-semibold transition-colors",
            ),
            rx.el.button(
                rx.icon("layers", class_name="h-3.5 w-3.5"),
                "Cards",
                on_click=[
                    FlashcardState.set_filter_category(cat),
                    rx.redirect("/flashcards"),
                ],
                class_name="inline-flex items-center justify-center gap-1.5 px-3 py-2 rounded-lg bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-xs font-semibold hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors",
            ),
            class_name="flex items-center gap-2",
        ),
        class_name="p-5 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 hover:border-blue-300 dark:hover:border-blue-700 transition-all",
    )


def metric_card(
    label: str, value: rx.Var | str, icon: str, accent: str
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(icon, class_name=f"h-5 w-5 {accent}"),
                class_name="h-10 w-10 rounded-lg bg-blue-50 dark:bg-blue-950 flex items-center justify-center",
            ),
            class_name="mb-4",
        ),
        rx.el.p(
            value,
            class_name="text-3xl font-bold text-gray-900 dark:text-white mb-1",
        ),
        rx.el.p(
            label,
            class_name="text-sm text-gray-600 dark:text-gray-400 font-medium",
        ),
        class_name="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 hover:border-blue-300 dark:hover:border-blue-700 transition-colors",
    )


def quick_action(
    icon: str, title: str, description: str, href: str, color: str
) -> rx.Component:
    return rx.el.a(
        rx.el.div(
            rx.icon(icon, class_name=f"h-5 w-5 {color}"),
            class_name="h-10 w-10 rounded-lg bg-blue-50 dark:bg-blue-950 flex items-center justify-center shrink-0",
        ),
        rx.el.div(
            rx.el.p(
                title,
                class_name="text-sm font-semibold text-gray-900 dark:text-white",
            ),
            rx.el.p(
                description,
                class_name="text-xs text-gray-600 dark:text-gray-400 mt-0.5",
            ),
        ),
        rx.icon(
            "arrow-right", class_name="h-4 w-4 text-gray-400 ml-auto shrink-0"
        ),
        href=href,
        class_name="flex items-center gap-3 p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 hover:border-blue-400 dark:hover:border-blue-600 hover:shadow-sm transition-all",
    )


def category_distribution_row(stat: CategoryStat) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.span(
                stat["category"],
                class_name="text-sm font-semibold text-gray-900 dark:text-white",
            ),
            rx.el.span(
                f"{stat['total']} cards",
                class_name="text-xs text-gray-500 dark:text-gray-400 ml-auto",
            ),
            class_name="flex items-center justify-between mb-2",
        ),
        rx.el.div(
            rx.el.div(
                class_name="h-full bg-blue-500 rounded-full transition-all",
                style={
                    "width": rx.cond(
                        FlashcardState.total_cards > 0,
                        (
                            stat["total"] * 100 / FlashcardState.total_cards
                        ).to_string()
                        + "%",
                        "0%",
                    )
                },
            ),
            class_name="h-2 w-full bg-gray-100 dark:bg-gray-800 rounded-full overflow-hidden",
        ),
        class_name="mb-3",
    )


def recent_card_row(card: Flashcard) -> rx.Component:
    return rx.el.a(
        rx.el.div(
            rx.el.span(
                card["category"],
                class_name="px-2 py-0.5 rounded-full bg-blue-100 dark:bg-blue-900/40 text-blue-700 dark:text-blue-300 text-xs font-semibold w-fit",
            ),
            class_name="mb-2",
        ),
        rx.el.p(
            card["question"],
            class_name="text-sm font-medium text-gray-900 dark:text-white line-clamp-2",
        ),
        rx.el.div(
            rx.el.span(
                rx.icon("check", class_name="h-3 w-3 text-green-600"),
                card["times_correct"].to_string(),
                class_name="flex items-center gap-1 text-xs text-gray-600 dark:text-gray-400",
            ),
            rx.el.span(
                rx.icon("x", class_name="h-3 w-3 text-red-600"),
                card["times_wrong"].to_string(),
                class_name="flex items-center gap-1 text-xs text-gray-600 dark:text-gray-400",
            ),
            class_name="flex items-center gap-3 mt-2",
        ),
        href=f"/flashcards/{card['id']}",
        class_name="block p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 hover:border-blue-400 dark:hover:border-blue-600 transition-colors",
    )


def dashboard_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Dashboard",
                    class_name="text-3xl font-bold text-gray-900 dark:text-white",
                ),
                rx.el.p(
                    "Your learning hub at a glance.",
                    class_name="text-gray-600 dark:text-gray-400 mt-1",
                ),
                class_name="mb-8",
            ),
            rx.el.div(
                metric_card(
                    "Total Flashcards",
                    FlashcardState.total_cards.to_string(),
                    "layers",
                    "text-blue-600 dark:text-blue-400",
                ),
                metric_card(
                    "Total Reviews",
                    FlashcardState.total_reviews.to_string(),
                    "repeat",
                    "text-blue-600 dark:text-blue-400",
                ),
                metric_card(
                    "Accuracy",
                    f"{FlashcardState.accuracy:.1f}%",
                    "target",
                    "text-green-600 dark:text-green-400",
                ),
                metric_card(
                    "Day Streak",
                    FlashcardState.streak_count.to_string() + " 🔥",
                    "flame",
                    "text-orange-600 dark:text-orange-400",
                ),
                metric_card(
                    "Longest Streak",
                    FlashcardState.longest_streak.to_string() + "d",
                    "trophy",
                    "text-yellow-600 dark:text-yellow-400",
                ),
                metric_card(
                    "Difficult Cards",
                    FlashcardState.difficult_count.to_string(),
                    "triangle-alert",
                    "text-red-600 dark:text-red-400",
                ),
                class_name="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4 mb-8",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "target",
                            class_name="h-5 w-5 text-blue-600 dark:text-blue-400",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "Daily goal",
                                class_name="text-xs font-bold text-gray-500 dark:text-gray-400 uppercase tracking-wide",
                            ),
                            rx.el.p(
                                FlashcardState.daily_progress.to_string()
                                + " / "
                                + FlashcardState.daily_goal.to_string()
                                + " cards reviewed",
                                class_name="text-base font-bold text-gray-900 dark:text-white",
                            ),
                        ),
                        rx.el.span(
                            f"{FlashcardState.daily_goal_percent:.0f}%",
                            class_name="ml-auto text-2xl font-bold text-blue-600 dark:text-blue-400",
                        ),
                        class_name="flex items-center gap-3 mb-3",
                    ),
                    rx.el.div(
                        rx.el.div(
                            class_name="h-full bg-gradient-to-r from-blue-500 to-blue-600 rounded-full transition-all",
                            style={
                                "width": f"{FlashcardState.daily_goal_percent}%"
                            },
                        ),
                        class_name="h-2.5 w-full bg-gray-100 dark:bg-gray-800 rounded-full overflow-hidden",
                    ),
                    class_name="p-5 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
                ),
                class_name="mb-8",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.h2(
                        "Placement subjects",
                        class_name="text-lg font-semibold text-gray-900 dark:text-white",
                    ),
                    rx.el.p(
                        "Click a subject to dive into its flashcards or study session.",
                        class_name="text-sm text-gray-600 dark:text-gray-400 mt-0.5",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.foreach(
                        FlashcardState.placement_subject_stats, subject_card
                    ),
                    class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4",
                ),
                class_name="mb-8",
            ),
            rx.el.div(
                rx.el.h2(
                    "Smart study modes",
                    class_name="text-lg font-semibold text-gray-900 dark:text-white mb-4",
                ),
                rx.el.div(
                    rx.el.button(
                        rx.el.div(
                            rx.icon(
                                "book-open",
                                class_name="h-5 w-5 text-blue-600 dark:text-blue-400",
                            ),
                            class_name="h-10 w-10 rounded-lg bg-blue-50 dark:bg-blue-950/40 flex items-center justify-center shrink-0",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "Study All",
                                class_name="text-sm font-bold text-gray-900 dark:text-white text-left",
                            ),
                            rx.el.p(
                                "Every card across all subjects",
                                class_name="text-xs text-gray-600 dark:text-gray-400 mt-0.5 text-left",
                            ),
                            class_name="flex-1 min-w-0",
                        ),
                        rx.icon(
                            "arrow-right",
                            class_name="h-4 w-4 text-gray-400 ml-auto shrink-0",
                        ),
                        on_click=lambda: StudyState.start_mode_session(
                            "normal"
                        ),
                        class_name="w-full flex items-center gap-3 p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 hover:border-blue-400 dark:hover:border-blue-600 transition-all",
                    ),
                    rx.el.a(
                        rx.el.div(
                            rx.icon(
                                "layers",
                                class_name="h-5 w-5 text-purple-600 dark:text-purple-400",
                            ),
                            class_name="h-10 w-10 rounded-lg bg-purple-50 dark:bg-purple-950/40 flex items-center justify-center shrink-0",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "Study by Subject",
                                class_name="text-sm font-bold text-gray-900 dark:text-white text-left",
                            ),
                            rx.el.p(
                                "Pick one subject and focus",
                                class_name="text-xs text-gray-600 dark:text-gray-400 mt-0.5 text-left",
                            ),
                            class_name="flex-1 min-w-0",
                        ),
                        rx.icon(
                            "arrow-right",
                            class_name="h-4 w-4 text-gray-400 ml-auto shrink-0",
                        ),
                        href="/study",
                        class_name="w-full flex items-center gap-3 p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 hover:border-blue-400 dark:hover:border-blue-600 transition-all",
                    ),
                    rx.el.button(
                        rx.el.div(
                            rx.icon(
                                "history",
                                class_name="h-5 w-5 text-orange-600 dark:text-orange-400",
                            ),
                            class_name="h-10 w-10 rounded-lg bg-orange-50 dark:bg-orange-950/40 flex items-center justify-center shrink-0",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "Review Incorrect",
                                class_name="text-sm font-bold text-gray-900 dark:text-white text-left",
                            ),
                            rx.el.p(
                                "Cards you got wrong recently",
                                class_name="text-xs text-gray-600 dark:text-gray-400 mt-0.5 text-left",
                            ),
                            class_name="flex-1 min-w-0",
                        ),
                        rx.icon(
                            "arrow-right",
                            class_name="h-4 w-4 text-gray-400 ml-auto shrink-0",
                        ),
                        on_click=lambda: StudyState.start_mode_session(
                            "recent_wrong"
                        ),
                        class_name="w-full flex items-center gap-3 p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 hover:border-blue-400 dark:hover:border-blue-600 transition-all",
                    ),
                    rx.el.button(
                        rx.el.div(
                            rx.icon(
                                "shuffle",
                                class_name="h-5 w-5 text-emerald-600 dark:text-emerald-400",
                            ),
                            class_name="h-10 w-10 rounded-lg bg-emerald-50 dark:bg-emerald-950/40 flex items-center justify-center shrink-0",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "Random Flashcards",
                                class_name="text-sm font-bold text-gray-900 dark:text-white text-left",
                            ),
                            rx.el.p(
                                "Mixed across all subjects",
                                class_name="text-xs text-gray-600 dark:text-gray-400 mt-0.5 text-left",
                            ),
                            class_name="flex-1 min-w-0",
                        ),
                        rx.icon(
                            "arrow-right",
                            class_name="h-4 w-4 text-gray-400 ml-auto shrink-0",
                        ),
                        on_click=lambda: StudyState.start_mode_session("mixed"),
                        class_name="w-full flex items-center gap-3 p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 hover:border-blue-400 dark:hover:border-blue-600 transition-all",
                    ),
                    rx.el.button(
                        rx.el.div(
                            rx.icon(
                                "flame",
                                class_name="h-5 w-5 text-red-600 dark:text-red-400",
                            ),
                            class_name="h-10 w-10 rounded-lg bg-red-50 dark:bg-red-950/40 flex items-center justify-center shrink-0",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "Most Difficult",
                                class_name="text-sm font-bold text-gray-900 dark:text-white text-left",
                            ),
                            rx.el.p(
                                "Where wrong > correct",
                                class_name="text-xs text-gray-600 dark:text-gray-400 mt-0.5 text-left",
                            ),
                            class_name="flex-1 min-w-0",
                        ),
                        rx.icon(
                            "arrow-right",
                            class_name="h-4 w-4 text-gray-400 ml-auto shrink-0",
                        ),
                        on_click=lambda: StudyState.start_mode_session("weak"),
                        class_name="w-full flex items-center gap-3 p-4 rounded-xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 hover:border-blue-400 dark:hover:border-blue-600 transition-all",
                    ),
                    class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3",
                ),
                class_name="mb-8",
            ),
            rx.el.div(
                rx.el.h2(
                    "Achievements",
                    class_name="text-lg font-semibold text-gray-900 dark:text-white mb-4",
                ),
                rx.el.div(
                    rx.foreach(FlashcardState.achievements, achievement_badge),
                    class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3",
                ),
                class_name="mb-8",
            ),
            rx.el.div(
                rx.el.h2(
                    "Quick actions",
                    class_name="text-lg font-semibold text-gray-900 dark:text-white mb-4",
                ),
                rx.el.div(
                    quick_action(
                        "plus",
                        "Add flashcard",
                        "Create a new flashcard",
                        "/flashcards",
                        "text-blue-600 dark:text-blue-400",
                    ),
                    quick_action(
                        "graduation-cap",
                        "Start studying",
                        "Review your cards",
                        "/study",
                        "text-blue-600 dark:text-blue-400",
                    ),
                    quick_action(
                        "flame",
                        "Difficult cards",
                        "Focus on weak spots",
                        "/difficult",
                        "text-red-600 dark:text-red-400",
                    ),
                    quick_action(
                        "chart-bar",
                        "View statistics",
                        "See your analytics",
                        "/statistics",
                        "text-blue-600 dark:text-blue-400",
                    ),
                    class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-3",
                ),
                class_name="mb-8",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.h2(
                        "Category distribution",
                        class_name="text-lg font-semibold text-gray-900 dark:text-white mb-4",
                    ),
                    rx.el.div(
                        rx.cond(
                            FlashcardState.category_distribution.length() > 0,
                            rx.foreach(
                                FlashcardState.category_stats,
                                category_distribution_row,
                            ),
                            rx.el.p(
                                "No flashcards yet.",
                                class_name="text-sm text-gray-500",
                            ),
                        ),
                        class_name="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
                    ),
                ),
                rx.el.div(
                    rx.el.h2(
                        "Recent flashcards",
                        class_name="text-lg font-semibold text-gray-900 dark:text-white mb-4",
                    ),
                    rx.el.div(
                        rx.cond(
                            FlashcardState.recent_cards.length() > 0,
                            rx.el.div(
                                rx.foreach(
                                    FlashcardState.recent_cards, recent_card_row
                                ),
                                class_name="flex flex-col gap-3",
                            ),
                            rx.el.p(
                                "No flashcards yet.",
                                class_name="text-sm text-gray-500",
                            ),
                        ),
                    ),
                ),
                class_name="grid grid-cols-1 lg:grid-cols-2 gap-6",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10",
        ),
    )