import reflex as rx
from flashmaster_development.states.flashcard_state import FlashcardState, CategoryStat


def metric_card(
    label: str,
    value: rx.Var | str,
    icon: str,
    accent: str,
    sub: rx.Var | str = "",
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
        rx.cond(
            sub != "",
            rx.el.p(
                sub, class_name="text-xs text-gray-500 dark:text-gray-500 mt-2"
            ),
            rx.fragment(),
        ),
        class_name="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
    )


def category_perf_row(stat: CategoryStat) -> rx.Component:
    reviews = stat["correct"] + stat["wrong"]
    return rx.el.div(
        rx.el.div(
            rx.el.span(
                stat["category"],
                class_name="text-base font-bold text-gray-900 dark:text-white",
            ),
            rx.el.span(
                f"{stat['accuracy']:.1f}%",
                class_name=rx.cond(
                    stat["accuracy"] >= 70,
                    "text-sm font-bold text-green-600 dark:text-green-400 ml-auto",
                    rx.cond(
                        stat["accuracy"] >= 40,
                        "text-sm font-bold text-yellow-600 dark:text-yellow-400 ml-auto",
                        "text-sm font-bold text-red-600 dark:text-red-400 ml-auto",
                    ),
                ),
            ),
            class_name="flex items-center mb-2",
        ),
        rx.el.div(
            rx.el.div(
                class_name=rx.cond(
                    stat["accuracy"] >= 70,
                    "h-full bg-green-500 rounded-full transition-all",
                    rx.cond(
                        stat["accuracy"] >= 40,
                        "h-full bg-yellow-500 rounded-full transition-all",
                        "h-full bg-red-500 rounded-full transition-all",
                    ),
                ),
                style={"width": f"{stat['accuracy']}%"},
            ),
            class_name="h-2 w-full bg-gray-100 dark:bg-gray-800 rounded-full overflow-hidden mb-2",
        ),
        rx.el.div(
            rx.el.span(
                f"{stat['total']} cards",
                class_name="text-xs text-gray-500 dark:text-gray-400",
            ),
            rx.el.span(
                rx.icon("check", class_name="h-3 w-3 text-green-600"),
                stat["correct"].to_string(),
                class_name="inline-flex items-center gap-1 text-xs text-gray-600 dark:text-gray-400 ml-3",
            ),
            rx.el.span(
                rx.icon("x", class_name="h-3 w-3 text-red-600"),
                stat["wrong"].to_string(),
                class_name="inline-flex items-center gap-1 text-xs text-gray-600 dark:text-gray-400 ml-3",
            ),
            rx.el.span(
                f"{reviews} reviews",
                class_name="text-xs text-gray-500 dark:text-gray-400 ml-auto",
            ),
            class_name="flex items-center",
        ),
        class_name="p-5 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
    )


def needs_revision_row(stat: CategoryStat) -> rx.Component:
    return rx.cond(
        (stat["correct"] + stat["wrong"] > 0) & (stat["accuracy"] < 60),
        rx.el.div(
            rx.icon(
                "triangle-alert",
                class_name="h-4 w-4 text-orange-600 dark:text-orange-400 shrink-0",
            ),
            rx.el.div(
                rx.el.p(
                    stat["category"],
                    class_name="text-sm font-bold text-gray-900 dark:text-white",
                ),
                rx.el.p(
                    f"{stat['accuracy']:.1f}% accuracy — needs more revision",
                    class_name="text-xs text-gray-600 dark:text-gray-400",
                ),
            ),
            rx.el.a(
                "Study",
                href="/study",
                class_name="ml-auto px-3 py-1.5 rounded-lg bg-orange-600 hover:bg-orange-700 text-white text-xs font-semibold",
            ),
            class_name="flex items-center gap-3 p-4 rounded-xl bg-orange-50 dark:bg-orange-950/20 border border-orange-200 dark:border-orange-900",
        ),
        rx.fragment(),
    )


def insight_card(card_data, icon: str, label: str, color: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(icon, class_name=f"h-4 w-4 {color}"),
                class_name="h-9 w-9 rounded-lg bg-blue-50 dark:bg-blue-950 flex items-center justify-center",
            ),
            rx.el.p(
                label,
                class_name="text-xs font-bold text-gray-500 dark:text-gray-400 uppercase tracking-wide ml-auto",
            ),
            class_name="flex items-center mb-3",
        ),
        rx.el.a(
            rx.el.h4(
                card_data["question"],
                class_name="text-sm font-bold text-gray-900 dark:text-white line-clamp-2 mb-2 hover:text-blue-600 dark:hover:text-blue-400 transition-colors",
            ),
            href=f"/flashcards/{card_data['id']}",
        ),
        rx.el.div(
            rx.el.span(
                card_data["category"],
                class_name="px-2 py-0.5 rounded-full bg-blue-100 dark:bg-blue-900/40 text-blue-700 dark:text-blue-300 text-xs font-semibold w-fit",
            ),
            rx.el.span(
                rx.icon("check", class_name="h-3 w-3 text-green-600"),
                card_data["times_correct"].to_string(),
                class_name="inline-flex items-center gap-1 text-xs text-gray-600 dark:text-gray-400 ml-3",
            ),
            rx.el.span(
                rx.icon("x", class_name="h-3 w-3 text-red-600"),
                card_data["times_wrong"].to_string(),
                class_name="inline-flex items-center gap-1 text-xs text-gray-600 dark:text-gray-400 ml-2",
            ),
            class_name="flex items-center",
        ),
        class_name="p-5 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
    )


def readiness_card() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "rocket",
                    class_name="h-6 w-6 text-white",
                ),
                class_name="h-12 w-12 rounded-xl bg-gradient-to-br from-blue-500 to-blue-700 flex items-center justify-center",
            ),
            rx.el.div(
                rx.el.p(
                    "Placement Readiness",
                    class_name="text-xs font-bold text-gray-500 dark:text-gray-400 uppercase tracking-wide",
                ),
                rx.el.p(
                    FlashcardState.readiness_label,
                    class_name="text-xl font-bold text-gray-900 dark:text-white",
                ),
            ),
            rx.el.div(
                rx.el.p(
                    f"{FlashcardState.readiness_score:.0f}",
                    class_name="text-4xl font-bold text-blue-600 dark:text-blue-400 leading-none",
                ),
                rx.el.p(
                    "/ 100",
                    class_name="text-xs text-gray-500 dark:text-gray-400 font-semibold",
                ),
                class_name="ml-auto text-right",
            ),
            class_name="flex items-center gap-4 mb-4",
        ),
        rx.el.div(
            rx.el.div(
                class_name="h-full bg-gradient-to-r from-blue-500 to-blue-700 rounded-full transition-all",
                style={"width": f"{FlashcardState.readiness_score}%"},
            ),
            class_name="h-3 w-full bg-gray-100 dark:bg-gray-800 rounded-full overflow-hidden mb-3",
        ),
        rx.el.p(
            "Score combines accuracy and coverage across DSA, OS, DBMS, CN, OOP, Java, and Python.",
            class_name="text-xs text-gray-600 dark:text-gray-400",
        ),
        class_name="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
    )


def recommended_card() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(
                "lightbulb",
                class_name="h-6 w-6 text-yellow-600 dark:text-yellow-400",
            ),
            class_name="h-12 w-12 rounded-xl bg-yellow-100 dark:bg-yellow-950/40 flex items-center justify-center mb-4",
        ),
        rx.el.p(
            "Recommended next subject",
            class_name="text-xs font-bold text-gray-500 dark:text-gray-400 uppercase tracking-wide mb-1",
        ),
        rx.el.p(
            FlashcardState.recommended_subject,
            class_name="text-2xl font-bold text-gray-900 dark:text-white mb-3",
        ),
        rx.el.p(
            "Based on weakest accuracy and lowest coverage. Strengthen this first to lift your readiness score.",
            class_name="text-xs text-gray-600 dark:text-gray-400 mb-4",
        ),
        rx.el.a(
            rx.icon("graduation-cap", class_name="h-4 w-4"),
            "Study now",
            href="/study",
            class_name="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-sm font-semibold transition-colors",
        ),
        class_name="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
    )


def subject_bar_row(item) -> rx.Component:
    acc = item["accuracy"].to(float)
    return rx.el.div(
        rx.el.div(
            rx.el.span(
                item["subject"],
                class_name="text-sm font-bold text-gray-900 dark:text-white",
            ),
            rx.el.span(
                f"{acc:.1f}%",
                class_name=rx.cond(
                    acc >= 70,
                    "ml-auto text-sm font-bold text-green-600 dark:text-green-400",
                    rx.cond(
                        acc >= 40,
                        "ml-auto text-sm font-bold text-yellow-600 dark:text-yellow-400",
                        "ml-auto text-sm font-bold text-red-600 dark:text-red-400",
                    ),
                ),
            ),
            class_name="flex items-center mb-1.5",
        ),
        rx.el.div(
            rx.el.div(
                class_name=rx.cond(
                    acc >= 70,
                    "h-full bg-gradient-to-r from-green-400 to-green-600 rounded-full transition-all",
                    rx.cond(
                        acc >= 40,
                        "h-full bg-gradient-to-r from-yellow-400 to-yellow-600 rounded-full transition-all",
                        "h-full bg-gradient-to-r from-red-400 to-red-600 rounded-full transition-all",
                    ),
                ),
                style={"width": f"{acc}%"},
            ),
            class_name="h-3 w-full bg-gray-100 dark:bg-gray-800 rounded-full overflow-hidden",
        ),
        rx.el.div(
            rx.el.span(
                rx.icon("check", class_name="h-3 w-3 text-green-600"),
                item["correct"].to_string(),
                class_name="inline-flex items-center gap-1 text-xs text-gray-600 dark:text-gray-400",
            ),
            rx.el.span(
                rx.icon("x", class_name="h-3 w-3 text-red-600"),
                item["wrong"].to_string(),
                class_name="inline-flex items-center gap-1 text-xs text-gray-600 dark:text-gray-400 ml-3",
            ),
            class_name="flex items-center mt-1.5",
        ),
        class_name="mb-4",
    )


def subject_accuracy_chart() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h3(
                "Subject accuracy",
                class_name="text-base font-bold text-gray-900 dark:text-white",
            ),
            rx.el.p(
                "Accuracy % per placement subject",
                class_name="text-xs text-gray-500 dark:text-gray-400 mt-0.5",
            ),
            class_name="mb-4",
        ),
        rx.el.div(
            rx.foreach(FlashcardState.subject_accuracy_data, subject_bar_row),
        ),
        class_name="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
    )


def correct_vs_wrong_chart() -> rx.Component:
    correct = FlashcardState.total_correct
    wrong = FlashcardState.total_wrong
    total = FlashcardState.total_reviews
    correct_pct = rx.cond(total > 0, (correct * 100 / total).to(float), 0.0)
    wrong_pct = rx.cond(total > 0, (wrong * 100 / total).to(float), 0.0)
    return rx.el.div(
        rx.el.div(
            rx.el.h3(
                "Correct vs Wrong",
                class_name="text-base font-bold text-gray-900 dark:text-white",
            ),
            rx.el.p(
                "Lifetime review distribution",
                class_name="text-xs text-gray-500 dark:text-gray-400 mt-0.5",
            ),
            class_name="mb-4",
        ),
        rx.cond(
            total > 0,
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        class_name="h-full bg-gradient-to-r from-green-400 to-green-600 transition-all",
                        style={"width": f"{correct_pct}%"},
                    ),
                    rx.el.div(
                        class_name="h-full bg-gradient-to-r from-red-400 to-red-600 transition-all",
                        style={"width": f"{wrong_pct}%"},
                    ),
                    class_name="flex h-8 w-full rounded-xl overflow-hidden bg-gray-100 dark:bg-gray-800 mb-6",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.icon(
                                "check",
                                class_name="h-5 w-5 text-green-600 dark:text-green-400",
                            ),
                            class_name="h-10 w-10 rounded-lg bg-green-100 dark:bg-green-950/40 flex items-center justify-center",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "Correct",
                                class_name="text-xs text-gray-600 dark:text-gray-400 font-medium",
                            ),
                            rx.el.p(
                                correct.to_string(),
                                class_name="text-xl font-bold text-green-600 dark:text-green-400",
                            ),
                            rx.el.p(
                                f"{correct_pct:.1f}%",
                                class_name="text-xs text-gray-500 dark:text-gray-400",
                            ),
                        ),
                        class_name="flex items-center gap-3 p-4 rounded-xl bg-green-50 dark:bg-green-950/20 border border-green-200 dark:border-green-900",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.icon(
                                "x",
                                class_name="h-5 w-5 text-red-600 dark:text-red-400",
                            ),
                            class_name="h-10 w-10 rounded-lg bg-red-100 dark:bg-red-950/40 flex items-center justify-center",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "Wrong",
                                class_name="text-xs text-gray-600 dark:text-gray-400 font-medium",
                            ),
                            rx.el.p(
                                wrong.to_string(),
                                class_name="text-xl font-bold text-red-600 dark:text-red-400",
                            ),
                            rx.el.p(
                                f"{wrong_pct:.1f}%",
                                class_name="text-xs text-gray-500 dark:text-gray-400",
                            ),
                        ),
                        class_name="flex items-center gap-3 p-4 rounded-xl bg-red-50 dark:bg-red-950/20 border border-red-200 dark:border-red-900",
                    ),
                    class_name="grid grid-cols-2 gap-3",
                ),
            ),
            rx.el.div(
                rx.icon(
                    "chart-pie",
                    class_name="h-10 w-10 text-gray-300 dark:text-gray-700 mx-auto mb-2",
                ),
                rx.el.p(
                    "Review some cards to see your accuracy breakdown.",
                    class_name="text-sm text-gray-500 dark:text-gray-400",
                ),
                class_name="text-center py-12",
            ),
        ),
        class_name="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
    )


def trend_bar(item) -> rx.Component:
    reviews = item["reviews"].to(int)
    height_pct = rx.cond(
        reviews > 0,
        rx.cond(
            reviews >= 20,
            100.0,
            (reviews * 5).to(float),
        ),
        4.0,
    )
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                reviews.to_string(),
                class_name="text-[10px] font-bold text-gray-700 dark:text-gray-300 mb-1",
            ),
            rx.el.div(
                class_name=rx.cond(
                    reviews > 0,
                    "w-full bg-gradient-to-t from-blue-500 to-blue-400 rounded-t-md transition-all min-h-[4px]",
                    "w-full bg-gray-200 dark:bg-gray-800 rounded-t-md min-h-[4px]",
                ),
                style={"height": f"{height_pct}%"},
            ),
            class_name="flex flex-col justify-end items-center w-full h-full",
        ),
        rx.el.p(
            item["day"],
            class_name="text-[11px] font-medium text-gray-600 dark:text-gray-400 mt-2",
        ),
        class_name="flex flex-col items-center flex-1 h-full",
    )


def activity_trend_chart() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h3(
                "Recent activity",
                class_name="text-base font-bold text-gray-900 dark:text-white",
            ),
            rx.el.p(
                "Estimated reviews over the last 7 days",
                class_name="text-xs text-gray-500 dark:text-gray-400 mt-0.5",
            ),
            class_name="mb-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.foreach(FlashcardState.activity_trend, trend_bar),
                class_name="flex items-end justify-between gap-2 h-48 w-full",
            ),
            class_name="px-2",
        ),
        class_name="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
    )


def statistics_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Statistics",
                    class_name="text-3xl font-bold text-gray-900 dark:text-white",
                ),
                rx.el.p(
                    "Detailed analytics on your learning performance.",
                    class_name="text-gray-600 dark:text-gray-400 mt-1",
                ),
                class_name="mb-8",
            ),
            rx.el.div(
                readiness_card(),
                recommended_card(),
                class_name="grid grid-cols-1 lg:grid-cols-2 gap-4 mb-8",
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
                    "Overall Accuracy",
                    f"{FlashcardState.accuracy:.1f}%",
                    "target",
                    "text-green-600 dark:text-green-400",
                ),
                metric_card(
                    "Difficult Cards",
                    FlashcardState.difficult_count.to_string(),
                    "flame",
                    "text-red-600 dark:text-red-400",
                ),
                class_name="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-8",
            ),
            rx.el.div(
                subject_accuracy_chart(),
                correct_vs_wrong_chart(),
                class_name="grid grid-cols-1 lg:grid-cols-2 gap-4 mb-8",
            ),
            rx.el.div(
                activity_trend_chart(),
                class_name="mb-8",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "trophy",
                            class_name="h-5 w-5 text-green-600 dark:text-green-400",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "Best category",
                                class_name="text-xs font-bold text-gray-500 dark:text-gray-400 uppercase tracking-wide",
                            ),
                            rx.el.p(
                                FlashcardState.best_category,
                                class_name="text-xl font-bold text-gray-900 dark:text-white",
                            ),
                        ),
                        class_name="flex items-center gap-3",
                    ),
                    class_name="p-5 rounded-2xl bg-green-50 dark:bg-green-950/20 border border-green-200 dark:border-green-900",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "trending-down",
                            class_name="h-5 w-5 text-red-600 dark:text-red-400",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "Weakest category",
                                class_name="text-xs font-bold text-gray-500 dark:text-gray-400 uppercase tracking-wide",
                            ),
                            rx.el.p(
                                FlashcardState.weakest_category,
                                class_name="text-xl font-bold text-gray-900 dark:text-white",
                            ),
                        ),
                        class_name="flex items-center gap-3",
                    ),
                    class_name="p-5 rounded-2xl bg-red-50 dark:bg-red-950/20 border border-red-200 dark:border-red-900",
                ),
                class_name="grid grid-cols-1 sm:grid-cols-2 gap-4 mb-8",
            ),
            rx.el.div(
                rx.el.h2(
                    "Category performance",
                    class_name="text-lg font-semibold text-gray-900 dark:text-white mb-4",
                ),
                rx.el.div(
                    rx.foreach(
                        FlashcardState.category_stats, category_perf_row
                    ),
                    class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4",
                ),
                class_name="mb-8",
            ),
            rx.el.div(
                rx.el.h2(
                    "Subjects needing revision",
                    class_name="text-lg font-semibold text-gray-900 dark:text-white mb-4",
                ),
                rx.cond(
                    FlashcardState.needs_revision_count > 0,
                    rx.el.div(
                        rx.foreach(
                            FlashcardState.category_stats, needs_revision_row
                        ),
                        class_name="flex flex-col gap-3",
                    ),
                    rx.el.div(
                        rx.icon(
                            "circle-check",
                            class_name="h-5 w-5 text-green-600 dark:text-green-400",
                        ),
                        rx.el.p(
                            "Great job — no subjects below 60% accuracy.",
                            class_name="text-sm font-medium text-gray-700 dark:text-gray-300",
                        ),
                        class_name="flex items-center gap-3 p-4 rounded-xl bg-green-50 dark:bg-green-950/20 border border-green-200 dark:border-green-900",
                    ),
                ),
                class_name="mb-8",
            ),
            rx.el.div(
                rx.el.h2(
                    "Card insights",
                    class_name="text-lg font-semibold text-gray-900 dark:text-white mb-4",
                ),
                rx.el.div(
                    rx.cond(
                        FlashcardState.most_missed_card_exists,
                        insight_card(
                            FlashcardState.most_missed_card,
                            "flame",
                            "Most missed",
                            "text-red-600 dark:text-red-400",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "No missed cards yet.",
                                class_name="text-sm text-gray-500",
                            ),
                            class_name="p-5 rounded-2xl bg-white dark:bg-gray-900 border border-dashed border-gray-300 dark:border-gray-700",
                        ),
                    ),
                    rx.cond(
                        FlashcardState.most_reviewed_card_exists,
                        insight_card(
                            FlashcardState.most_reviewed_card,
                            "repeat",
                            "Most reviewed",
                            "text-blue-600 dark:text-blue-400",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "No reviewed cards yet.",
                                class_name="text-sm text-gray-500",
                            ),
                            class_name="p-5 rounded-2xl bg-white dark:bg-gray-900 border border-dashed border-gray-300 dark:border-gray-700",
                        ),
                    ),
                    class_name="grid grid-cols-1 md:grid-cols-2 gap-4",
                ),
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10",
        ),
    )