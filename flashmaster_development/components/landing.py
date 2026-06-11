import reflex as rx
from flashmaster_development.states.flashcard_state import FlashcardState


def feature_card(
    icon: str, title: str, description: str, color: str
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name=f"h-6 w-6 {color}"),
            class_name=f"h-12 w-12 rounded-xl flex items-center justify-center mb-4 bg-opacity-10",
            style={"backgroundColor": "rgb(59 130 246 / 0.1)"},
        ),
        rx.el.h3(
            title,
            class_name="text-lg font-semibold text-gray-900 dark:text-white mb-2",
        ),
        rx.el.p(
            description,
            class_name="text-sm text-gray-600 dark:text-gray-400 leading-relaxed",
        ),
        class_name="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 hover:border-blue-300 dark:hover:border-blue-700 hover:shadow-lg hover:-translate-y-1 transition-all duration-200",
    )


def stat_box(value: rx.Var | str, label: str, icon: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(
                icon, class_name="h-5 w-5 text-blue-600 dark:text-blue-400"
            ),
            class_name="h-10 w-10 rounded-lg bg-blue-50 dark:bg-blue-950 flex items-center justify-center mb-3",
        ),
        rx.el.p(
            value,
            class_name="text-3xl font-bold text-gray-900 dark:text-white mb-1",
        ),
        rx.el.p(
            label,
            class_name="text-sm text-gray-600 dark:text-gray-400 font-medium",
        ),
        class_name="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
    )


def hero_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon("sparkles", class_name="h-3.5 w-3.5"),
                    rx.el.span(
                        "Built for CS placement preparation",
                        class_name="text-xs font-semibold",
                    ),
                    class_name="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-blue-50 dark:bg-blue-950 text-blue-700 dark:text-blue-300 mb-6",
                ),
                rx.el.h1(
                    "Master CS fundamentals, ",
                    rx.el.span(
                        "one card at a time",
                        class_name="bg-gradient-to-r from-blue-600 to-blue-400 bg-clip-text text-transparent",
                    ),
                    class_name="text-4xl sm:text-5xl lg:text-6xl font-extrabold tracking-tight text-gray-900 dark:text-white mb-6 leading-tight",
                ),
                rx.el.p(
                    "FlashMaster turns DSA, Operating Systems, DBMS, Computer Networks, and OOP into bite-sized flashcards. Track progress, identify weak spots, and ace your placement interviews.",
                    class_name="text-lg text-gray-600 dark:text-gray-400 mb-8 max-w-2xl mx-auto leading-relaxed",
                ),
                rx.el.div(
                    rx.el.a(
                        "Start studying free",
                        rx.icon("arrow-right", class_name="h-4 w-4"),
                        href="/study",
                        class_name="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-sm font-semibold transition-colors shadow-lg shadow-blue-600/20",
                    ),
                    rx.el.a(
                        rx.icon("layers", class_name="h-4 w-4"),
                        "Browse flashcards",
                        href="/flashcards",
                        class_name="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-white dark:bg-gray-900 hover:bg-gray-50 dark:hover:bg-gray-800 text-gray-900 dark:text-white border border-gray-200 dark:border-gray-700 text-sm font-semibold transition-colors",
                    ),
                    class_name="flex flex-col sm:flex-row items-center justify-center gap-3",
                ),
                class_name="text-center max-w-4xl mx-auto",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20 sm:py-28",
        ),
        class_name="relative overflow-hidden bg-gradient-to-b from-blue-50/40 to-white dark:from-blue-950/20 dark:to-gray-950",
    )


def stats_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "Your learning at a glance",
                    class_name="text-2xl sm:text-3xl font-bold text-gray-900 dark:text-white mb-2 text-center",
                ),
                rx.el.p(
                    "Real metrics tracked automatically as you study.",
                    class_name="text-gray-600 dark:text-gray-400 text-center mb-10",
                ),
                rx.el.div(
                    stat_box(
                        FlashcardState.total_cards.to_string(),
                        "Total Flashcards",
                        "layers",
                    ),
                    stat_box(
                        FlashcardState.total_reviews.to_string(),
                        "Reviews Completed",
                        "repeat",
                    ),
                    stat_box(
                        f"{FlashcardState.accuracy:.1f}%",
                        "Accuracy Rate",
                        "target",
                    ),
                    stat_box(
                        FlashcardState.categories.length().to_string(),
                        "Categories",
                        "folder",
                    ),
                    class_name="grid grid-cols-2 lg:grid-cols-4 gap-4",
                ),
                class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8",
            ),
            class_name="py-16 sm:py-20",
        ),
        class_name="bg-gray-50 dark:bg-gray-900/50 border-y border-gray-200 dark:border-gray-800",
    )


def features_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "Everything you need to succeed",
                    class_name="text-2xl sm:text-3xl font-bold text-gray-900 dark:text-white mb-2 text-center",
                ),
                rx.el.p(
                    "Powerful features designed for serious learners.",
                    class_name="text-gray-600 dark:text-gray-400 text-center mb-12",
                ),
                rx.el.div(
                    feature_card(
                        "layers",
                        "Smart Flashcards",
                        "Create, edit, and organize flashcards across DSA, OS, DBMS, CN, and OOP categories.",
                        "text-blue-600 dark:text-blue-400",
                    ),
                    feature_card(
                        "graduation-cap",
                        "Interactive Study",
                        "Reveal answers, mark correct/wrong, skip cards, and navigate your study session smoothly.",
                        "text-blue-600 dark:text-blue-400",
                    ),
                    feature_card(
                        "chart-bar",
                        "Detailed Analytics",
                        "Track per-category performance, accuracy trends, and identify subjects needing more revision.",
                        "text-blue-600 dark:text-blue-400",
                    ),
                    feature_card(
                        "flame",
                        "Difficult Cards",
                        "Automatically surface cards you struggle with so you can focus your effort where it matters.",
                        "text-blue-600 dark:text-blue-400",
                    ),
                    feature_card(
                        "database",
                        "Persistent Progress",
                        "Your reviews and statistics are saved locally — pick up exactly where you left off.",
                        "text-blue-600 dark:text-blue-400",
                    ),
                    feature_card(
                        "moon",
                        "Light & Dark Mode",
                        "Beautiful interface in any environment. Switch themes with one click.",
                        "text-blue-600 dark:text-blue-400",
                    ),
                    class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6",
                ),
                class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8",
            ),
            class_name="py-16 sm:py-24",
        ),
    )


def cta_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h2(
                        "Ready to ace your placements?",
                        class_name="text-2xl sm:text-4xl font-bold text-white mb-4",
                    ),
                    rx.el.p(
                        "Jump into a study session right now. No signup required.",
                        class_name="text-blue-100 text-base sm:text-lg mb-8 max-w-xl mx-auto",
                    ),
                    rx.el.div(
                        rx.el.a(
                            rx.icon("play", class_name="h-4 w-4"),
                            "Start studying",
                            href="/study",
                            class_name="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-white hover:bg-gray-100 text-blue-700 text-sm font-semibold transition-colors",
                        ),
                        rx.el.a(
                            "View dashboard",
                            rx.icon("arrow-right", class_name="h-4 w-4"),
                            href="/dashboard",
                            class_name="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-blue-700 hover:bg-blue-800 text-white border border-blue-400/30 text-sm font-semibold transition-colors",
                        ),
                        class_name="flex flex-col sm:flex-row items-center justify-center gap-3",
                    ),
                    class_name="text-center",
                ),
                class_name="px-6 py-14 sm:py-20 rounded-3xl bg-gradient-to-br from-blue-600 to-blue-800 shadow-xl",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8",
        ),
        class_name="py-16",
    )


def testimonial_card(
    name: str, role: str, quote: str, initial: str
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(
                "quote",
                class_name="h-5 w-5 text-blue-500 dark:text-blue-400 mb-3",
            ),
            rx.el.p(
                quote,
                class_name="text-sm text-gray-700 dark:text-gray-300 leading-relaxed mb-4",
            ),
        ),
        rx.el.div(
            rx.el.div(
                initial,
                class_name="h-10 w-10 rounded-full bg-gradient-to-br from-blue-500 to-blue-700 flex items-center justify-center text-white font-bold text-sm",
            ),
            rx.el.div(
                rx.el.p(
                    name,
                    class_name="text-sm font-bold text-gray-900 dark:text-white",
                ),
                rx.el.p(
                    role,
                    class_name="text-xs text-gray-500 dark:text-gray-400",
                ),
            ),
            class_name="flex items-center gap-3",
        ),
        class_name="p-6 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 hover:border-blue-300 dark:hover:border-blue-700 transition-all",
    )


def testimonials_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "Loved by placement aspirants",
                    class_name="text-2xl sm:text-3xl font-bold text-gray-900 dark:text-white mb-2 text-center",
                ),
                rx.el.p(
                    "Real students using FlashMaster to land their dream offers.",
                    class_name="text-gray-600 dark:text-gray-400 text-center mb-12",
                ),
                rx.el.div(
                    testimonial_card(
                        "Priya Sharma",
                        "CSE • Placed at Microsoft",
                        "FlashMaster's spaced repetition turned my OS and DBMS prep around. The difficult cards page is genius — I knew exactly what to revisit.",
                        "P",
                    ),
                    testimonial_card(
                        "Arjun Mehta",
                        "IT • Placed at Amazon",
                        "I cleared three rounds of CN questions because of these flashcards. The subject-wise study mode kept me focused and the analytics showed real progress.",
                        "A",
                    ),
                    testimonial_card(
                        "Sneha Reddy",
                        "ECE • Placed at Goldman Sachs",
                        "The readiness score gave me confidence going into interviews. Mixed mode is the closest thing to a real interview drill I've found.",
                        "S",
                    ),
                    class_name="grid grid-cols-1 md:grid-cols-3 gap-6",
                ),
                class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8",
            ),
            class_name="py-16 sm:py-24 bg-gray-50 dark:bg-gray-900/40 border-y border-gray-200 dark:border-gray-800",
        ),
    )


def landing_page() -> rx.Component:
    return rx.el.div(
        hero_section(),
        stats_section(),
        features_section(),
        testimonials_section(),
        cta_section(),
    )