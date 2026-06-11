import reflex as rx
import json
import uuid
import datetime
from typing import TypedDict
import logging
from flashmaster_development.data.sample_cards import (
    get_sample_cards,
    DEFAULT_CATEGORIES as _DEFAULT_CATS,
)


class Flashcard(TypedDict):
    id: str
    question: str
    answer: str
    category: str
    difficulty: str
    times_correct: int
    times_wrong: int
    created_at: str
    last_wrong_at: str


class CategoryStat(TypedDict):
    category: str
    total: int
    correct: int
    wrong: int
    accuracy: float


SAMPLE_CARDS: list[Flashcard] = [
    {
        "id": c["id"],
        "question": c["question"],
        "answer": c["answer"],
        "category": c["category"],
        "difficulty": c["difficulty"],
        "times_correct": c["times_correct"],
        "times_wrong": c["times_wrong"],
        "created_at": c["created_at"],
        "last_wrong_at": c["last_wrong_at"],
    }
    for c in get_sample_cards()
]


DEFAULT_CATEGORIES = list(_DEFAULT_CATS)


class FlashcardState(rx.State):
    # NOTE: keep the LocalStorage default empty. Embedding the full SAMPLE_CARDS
    # JSON as a default string bloats the production JS bundle and can cause
    # the frontend build to be SIGKILL'd while rendering chunks. We lazily
    # return SAMPLE_CARDS from the `cards` computed var when storage is empty.
    cards_json: str = rx.LocalStorage("", name="flashmaster_cards")
    custom_categories_json: str = rx.LocalStorage(
        "", name="flashmaster_custom_categories"
    )
    last_study_date: str = rx.LocalStorage(
        "", name="flashmaster_last_study_date"
    )
    streak_count: int = rx.LocalStorage(0, name="flashmaster_streak_count")
    longest_streak: int = rx.LocalStorage(0, name="flashmaster_longest_streak")

    search_query: str = ""
    filter_category: str = "All"
    sort_by: str = "newest"

    show_form: bool = False
    edit_id: str = ""
    form_question: str = ""
    form_answer: str = ""
    form_category: str = "DSA"
    form_custom_category: str = ""
    form_use_custom: bool = False
    form_error: str = ""

    show_delete_confirm: bool = False
    delete_target_id: str = ""

    @rx.var
    def cards(self) -> list[Flashcard]:
        try:
            if not self.cards_json:
                return list(SAMPLE_CARDS)
            raw = json.loads(self.cards_json)
            result: list[Flashcard] = []
            norm_map = {
                "Object-Oriented Programming (OOP)": "OOP",
                "Database Management Systems (DBMS)": "DBMS",
                "Computer Networks (CN)": "CN",
                "Operating Systems": "OS",
                "Data Structures": "DSA",
                "Algorithms": "DSA",
            }
            for c in raw:
                cat = c.get("category", "Other")
                cat = norm_map.get(cat, cat)
                result.append(
                    {
                        "id": c.get("id", uuid.uuid4()),
                        "question": c.get("question", ""),
                        "answer": c.get("answer", ""),
                        "category": cat,
                        "difficulty": c.get("difficulty", "intermediate"),
                        "times_correct": int(c.get("times_correct", 0)),
                        "times_wrong": int(c.get("times_wrong", 0)),
                        "created_at": c.get("created_at", "2024-01-01"),
                        "last_wrong_at": c.get("last_wrong_at", ""),
                    }
                )
            return result
        except json.JSONDecodeError as jde:
            logging.exception("Unexpected error")
            logging.warning(
                f"Malformed local storage cards JSON (expected on blank or invalid storage): {jde}"
            )
            return []
        except Exception as e:
            logging.exception("Unexpected error")
            logging.warning(f"Expected error or recovery parsing cards: {e}")
            return []

    @rx.var
    def custom_categories(self) -> list[str]:
        try:
            return (
                json.loads(self.custom_categories_json)
                if self.custom_categories_json
                else []
            )
        except json.JSONDecodeError as jde:
            logging.exception("Unexpected error")
            logging.warning(
                f"Malformed local storage custom categories JSON (expected on blank or invalid storage): {jde}"
            )
            return []
        except Exception as e:
            logging.exception("Unexpected error")
            logging.warning(f"Expected error parsing custom categories: {e}")
            return []

    @rx.var
    def all_category_options(self) -> list[str]:
        result = list(DEFAULT_CATEGORIES)
        for c in self.custom_categories:
            if c not in result:
                result.append(c)
        return result

    @rx.var
    def total_cards(self) -> int:
        return len(self.cards)

    @rx.var
    def total_correct(self) -> int:
        return sum(c["times_correct"] for c in self.cards)

    @rx.var
    def total_wrong(self) -> int:
        return sum(c["times_wrong"] for c in self.cards)

    @rx.var
    def total_reviews(self) -> int:
        return self.total_correct + self.total_wrong

    @rx.var
    def accuracy(self) -> float:
        total = self.total_reviews
        return (self.total_correct / total * 100) if total > 0 else 0.0

    @rx.var
    def categories(self) -> list[str]:
        cats = set(c["category"] for c in self.cards)
        return sorted(cats)

    @rx.var
    def filter_options(self) -> list[str]:
        return ["All"] + self.all_category_options

    @rx.var
    def category_stats(self) -> list[CategoryStat]:
        result: list[CategoryStat] = []
        for cat in self.all_category_options:
            cat_cards = [c for c in self.cards if c["category"] == cat]
            total = len(cat_cards)
            correct = sum(c["times_correct"] for c in cat_cards)
            wrong = sum(c["times_wrong"] for c in cat_cards)
            reviews = correct + wrong
            acc = (correct / reviews * 100) if reviews > 0 else 0.0
            result.append(
                {
                    "category": cat,
                    "total": total,
                    "correct": correct,
                    "wrong": wrong,
                    "accuracy": acc,
                }
            )
        return result

    @rx.var
    def placement_subjects(self) -> list[str]:
        return ["DSA", "OS", "DBMS", "CN", "OOP", "Java", "Python"]

    @rx.var
    def placement_subject_stats(self) -> list[CategoryStat]:
        result: list[CategoryStat] = []
        for cat in ["DSA", "OS", "DBMS", "CN", "OOP", "Java", "Python"]:
            cat_cards = [c for c in self.cards if c["category"] == cat]
            total = len(cat_cards)
            correct = sum(c["times_correct"] for c in cat_cards)
            wrong = sum(c["times_wrong"] for c in cat_cards)
            reviews = correct + wrong
            acc = (correct / reviews * 100) if reviews > 0 else 0.0
            result.append(
                {
                    "category": cat,
                    "total": total,
                    "correct": correct,
                    "wrong": wrong,
                    "accuracy": acc,
                }
            )
        return result

    @rx.var
    def daily_goal(self) -> int:
        return 20

    @rx.var
    def daily_progress(self) -> int:
        return min(self.total_reviews, self.daily_goal)

    @rx.var
    def daily_goal_percent(self) -> float:
        if self.daily_goal == 0:
            return 0.0
        return min(self.daily_progress / self.daily_goal * 100, 100.0)

    @rx.var
    def achievements(self) -> list[dict[str, str | bool | int]]:
        subject_stats = {s["category"]: s for s in self.placement_subject_stats}

        def _mastered(cat: str) -> bool:
            s = subject_stats.get(cat)
            if not s:
                return False
            reviews = s["correct"] + s["wrong"]
            return reviews >= 10 and s["accuracy"] >= 80

        return [
            {
                "icon": "sparkles",
                "label": "First Review",
                "description": "Review your first flashcard",
                "unlocked": self.total_reviews >= 1,
            },
            {
                "icon": "book-open",
                "label": "10 Reviews",
                "description": "Complete 10 reviews",
                "unlocked": self.total_reviews >= 10,
            },
            {
                "icon": "medal",
                "label": "50 Reviews",
                "description": "Complete 50 reviews",
                "unlocked": self.total_reviews >= 50,
            },
            {
                "icon": "trophy",
                "label": "100 Reviews",
                "description": "Complete 100 reviews",
                "unlocked": self.total_reviews >= 100,
            },
            {
                "icon": "binary",
                "label": "DSA Master",
                "description": "80%+ accuracy on 10+ DSA reviews",
                "unlocked": _mastered("DSA"),
            },
            {
                "icon": "database",
                "label": "DBMS Master",
                "description": "80%+ accuracy on 10+ DBMS reviews",
                "unlocked": _mastered("DBMS"),
            },
            {
                "icon": "cpu",
                "label": "OS Master",
                "description": "80%+ accuracy on 10+ OS reviews",
                "unlocked": _mastered("OS"),
            },
            {
                "icon": "network",
                "label": "CN Master",
                "description": "80%+ accuracy on 10+ CN reviews",
                "unlocked": _mastered("CN"),
            },
            {
                "icon": "flame",
                "label": "First Streak",
                "description": "Study 3 days in a row",
                "unlocked": int(self.streak_count) >= 3,
            },
            {
                "icon": "target",
                "label": "Sharpshooter",
                "description": "70%+ accuracy",
                "unlocked": self.accuracy >= 70 and self.total_reviews >= 20,
            },
            {
                "icon": "graduation-cap",
                "label": "Scholar",
                "description": "Review 500 cards",
                "unlocked": self.total_reviews >= 500,
            },
            {
                "icon": "zap",
                "label": "Week Warrior",
                "description": "7 day streak",
                "unlocked": int(self.streak_count) >= 7,
            },
        ]

    @rx.var
    def category_distribution(self) -> list[dict[str, str | int]]:
        result: list[dict[str, str | int]] = []
        for cat in self.all_category_options:
            count = sum(1 for c in self.cards if c["category"] == cat)
            if count > 0:
                result.append({"category": cat, "count": count})
        return result

    @rx.var
    def filtered_cards(self) -> list[Flashcard]:
        cards = list(self.cards)
        if self.filter_category != "All":
            cards = [c for c in cards if c["category"] == self.filter_category]
        if self.search_query.strip():
            q = self.search_query.lower().strip()
            cards = [
                c
                for c in cards
                if q in c["question"].lower()
                or q in c["answer"].lower()
                or q in c["category"].lower()
            ]
        if self.sort_by == "newest":
            cards.sort(key=lambda c: c["created_at"], reverse=True)
        elif self.sort_by == "oldest":
            cards.sort(key=lambda c: c["created_at"])
        elif self.sort_by == "category":
            cards.sort(key=lambda c: c["category"])
        elif self.sort_by == "most_reviewed":
            cards.sort(
                key=lambda c: c["times_correct"] + c["times_wrong"],
                reverse=True,
            )
        elif self.sort_by == "hardest":
            cards.sort(
                key=lambda c: c["times_wrong"] - c["times_correct"],
                reverse=True,
            )
        return cards

    @rx.var
    def difficult_cards(self) -> list[Flashcard]:
        result = [
            c
            for c in self.cards
            if c["times_wrong"] > c["times_correct"]
            and (c["times_wrong"] + c["times_correct"]) > 0
        ]
        result.sort(
            key=lambda c: c["times_wrong"] - c["times_correct"], reverse=True
        )
        return result

    @rx.var
    def difficult_count(self) -> int:
        return len(self.difficult_cards)

    @rx.var
    def recent_cards(self) -> list[Flashcard]:
        cards = sorted(self.cards, key=lambda c: c["created_at"], reverse=True)
        return cards[:5]

    @rx.var
    def best_category(self) -> str:
        stats = [
            s for s in self.category_stats if s["correct"] + s["wrong"] > 0
        ]
        if not stats:
            return "—"
        return max(stats, key=lambda s: s["accuracy"])["category"]

    @rx.var
    def weakest_category(self) -> str:
        stats = [
            s for s in self.category_stats if s["correct"] + s["wrong"] > 0
        ]
        if not stats:
            return "—"
        return min(stats, key=lambda s: s["accuracy"])["category"]

    @rx.var
    def needs_revision_count(self) -> int:
        return sum(
            1
            for s in self.category_stats
            if (s["correct"] + s["wrong"] > 0) and s["accuracy"] < 60
        )

    @rx.var
    def most_missed_card(self) -> Flashcard:
        candidates = [c for c in self.cards if c["times_wrong"] > 0]
        if not candidates:
            return {
                "id": "",
                "question": "",
                "answer": "",
                "category": "",
                "difficulty": "",
                "times_correct": 0,
                "times_wrong": 0,
                "created_at": "",
                "last_wrong_at": "",
            }
        return max(candidates, key=lambda c: c["times_wrong"])

    @rx.var
    def most_missed_card_exists(self) -> bool:
        return self.most_missed_card["id"] != ""

    @rx.var
    def most_reviewed_card(self) -> Flashcard:
        candidates = [
            c for c in self.cards if (c["times_correct"] + c["times_wrong"]) > 0
        ]
        if not candidates:
            return {
                "id": "",
                "question": "",
                "answer": "",
                "category": "",
                "difficulty": "",
                "times_correct": 0,
                "times_wrong": 0,
                "created_at": "",
                "last_wrong_at": "",
            }
        return max(
            candidates, key=lambda c: c["times_correct"] + c["times_wrong"]
        )

    @rx.var
    def most_reviewed_card_exists(self) -> bool:
        return self.most_reviewed_card["id"] != ""

    @rx.var
    def readiness_score(self) -> float:
        subjects = ["DSA", "OS", "DBMS", "CN", "OOP", "Java", "Python"]
        total_weight = 0.0
        weighted_score = 0.0
        for cat in subjects:
            cat_cards = [c for c in self.cards if c["category"] == cat]
            if not cat_cards:
                continue
            correct = sum(c["times_correct"] for c in cat_cards)
            wrong = sum(c["times_wrong"] for c in cat_cards)
            reviews = correct + wrong
            coverage = min(reviews / max(len(cat_cards), 1), 1.0)
            acc = (correct / reviews) if reviews > 0 else 0.0
            score = (acc * 0.7 + coverage * 0.3) * 100
            weighted_score += score
            total_weight += 1
        if total_weight == 0:
            return 0.0
        return min(weighted_score / total_weight, 100.0)

    @rx.var
    def readiness_label(self) -> str:
        s = self.readiness_score
        if s >= 80:
            return "Interview Ready"
        if s >= 60:
            return "Strong Progress"
        if s >= 40:
            return "Building Up"
        if s >= 20:
            return "Just Starting"
        return "Get Started"

    @rx.var
    def recommended_subject(self) -> str:
        subjects = ["DSA", "OS", "DBMS", "CN", "OOP", "Java", "Python"]
        worst_cat = ""
        worst_score = 101.0
        for cat in subjects:
            cat_cards = [c for c in self.cards if c["category"] == cat]
            if not cat_cards:
                continue
            correct = sum(c["times_correct"] for c in cat_cards)
            wrong = sum(c["times_wrong"] for c in cat_cards)
            reviews = correct + wrong
            if reviews == 0:
                if worst_score > 0:
                    worst_score = 0
                    worst_cat = cat
                continue
            acc = correct / reviews * 100
            if acc < worst_score:
                worst_score = acc
                worst_cat = cat
        return worst_cat or "DSA"

    @rx.var
    def correct_vs_wrong_data(self) -> list[dict[str, str | int]]:
        return [
            {"name": "Correct", "value": self.total_correct, "fill": "#10b981"},
            {"name": "Wrong", "value": self.total_wrong, "fill": "#ef4444"},
        ]

    @rx.var
    def subject_accuracy_data(self) -> list[dict[str, str | int | float]]:
        result: list[dict[str, str | int | float]] = []
        for cat in ["DSA", "OS", "DBMS", "CN", "OOP", "Java", "Python"]:
            cat_cards = [c for c in self.cards if c["category"] == cat]
            correct = sum(c["times_correct"] for c in cat_cards)
            wrong = sum(c["times_wrong"] for c in cat_cards)
            reviews = correct + wrong
            acc = (correct / reviews * 100) if reviews > 0 else 0.0
            result.append(
                {
                    "subject": cat,
                    "accuracy": round(acc, 1),
                    "correct": correct,
                    "wrong": wrong,
                }
            )
        return result

    @rx.var
    def activity_trend(self) -> list[dict[str, str | int]]:
        today = datetime.date.today()
        result: list[dict[str, str | int]] = []
        wrong_dates: dict[str, int] = {}
        for c in self.cards:
            lw = c.get("last_wrong_at", "")
            if lw:
                try:
                    d = lw[:10]
                    wrong_dates[d] = wrong_dates.get(d, 0) + 1
                except Exception:
                    logging.exception("Unexpected error")
        total_reviews = self.total_reviews
        for i in range(6, -1, -1):
            day = today - datetime.timedelta(days=i)
            day_str = day.isoformat()
            wrong_count = wrong_dates.get(day_str, 0)
            est = (
                wrong_count * 3
                if wrong_count > 0
                else (int(total_reviews / 7) if i == 0 else 0)
            )
            result.append(
                {
                    "day": day.strftime("%a"),
                    "reviews": est,
                }
            )
        return result

    @rx.var
    def selected_card(self) -> Flashcard:
        empty: Flashcard = {
            "id": "",
            "question": "",
            "answer": "",
            "category": "",
            "difficulty": "",
            "times_correct": 0,
            "times_wrong": 0,
            "created_at": "",
            "last_wrong_at": "",
        }
        try:
            card_id = ""
            try:
                raw = getattr(self, "card_id", "")
                card_id = str(raw) if raw is not None else ""
            except Exception as e:
                logging.exception(f"Error reading card_id route param: {e}")
                card_id = ""
            if not card_id:
                try:
                    router = getattr(self, "router", None)
                    url = (
                        getattr(router, "url", None)
                        if router is not None
                        else None
                    )
                    path = ""
                    if isinstance(url, str):
                        path = url
                    elif url is not None:
                        path = getattr(url, "path", "") or ""
                    if path:
                        for sep in ("?", "#"):
                            if sep in path:
                                path = path.split(sep, 1)[0]
                        parts = [p for p in path.split("/") if p]
                        if len(parts) >= 2 and parts[0] == "flashcards":
                            card_id = parts[1]
                except Exception as e:
                    logging.exception(f"Error parsing url for card_id: {e}")
            if not card_id:
                return empty
            for c in self.cards:
                if c["id"] == card_id:
                    return c
            return empty
        except Exception as e:
            logging.exception(f"Error in selected_card: {e}")
            return empty

    @rx.var
    def selected_card_exists(self) -> bool:
        return self.selected_card["id"] != ""

    @rx.var
    def selected_card_reviews(self) -> int:
        return (
            self.selected_card["times_correct"]
            + self.selected_card["times_wrong"]
        )

    @rx.var
    def selected_card_accuracy(self) -> float:
        total = self.selected_card_reviews
        return (
            (self.selected_card["times_correct"] / total * 100)
            if total > 0
            else 0.0
        )

    def _save_cards(self, cards: list[Flashcard]):
        try:
            safe: list[Flashcard] = []
            seen_ids: set[str] = set()
            for c in cards:
                try:
                    if not isinstance(c, dict):
                        continue
                    cid = str(c.get("id") or uuid.uuid4())
                    if cid in seen_ids:
                        cid = str(uuid.uuid4())
                    seen_ids.add(cid)
                    safe.append(
                        {
                            "id": cid,
                            "question": str(c.get("question", "")),
                            "answer": str(c.get("answer", "")),
                            "category": str(c.get("category", "Other"))
                            or "Other",
                            "difficulty": str(
                                c.get("difficulty", "intermediate")
                            ),
                            "times_correct": max(
                                0, int(c.get("times_correct", 0) or 0)
                            ),
                            "times_wrong": max(
                                0, int(c.get("times_wrong", 0) or 0)
                            ),
                            "created_at": str(
                                c.get("created_at", "2024-01-01")
                            ),
                            "last_wrong_at": str(c.get("last_wrong_at", "")),
                        }
                    )
                except Exception as e:
                    logging.exception(f"Skipping malformed card: {e}")
                    continue
            self.cards_json = json.dumps(safe)
        except Exception as e:
            logging.exception(f"Error saving cards: {e}")

    @rx.event
    def load_sample_cards(self):
        try:
            self.cards_json = json.dumps(SAMPLE_CARDS)
        except Exception as e:
            logging.exception(f"Error loading sample cards: {e}")
            self.cards_json = ""

    @rx.event
    def set_search_query(self, value: str):
        self.search_query = value

    @rx.event
    def set_filter_category(self, value: str):
        self.filter_category = value

    @rx.event
    def set_sort_by(self, value: str):
        self.sort_by = value

    @rx.event
    def open_add_form(self):
        self.show_form = True
        self.edit_id = ""
        self.form_question = ""
        self.form_answer = ""
        self.form_category = "DSA"
        self.form_custom_category = ""
        self.form_use_custom = False
        self.form_error = ""

    @rx.event
    def open_edit_form(self, card_id: str):
        for c in self.cards:
            if c["id"] == card_id:
                self.show_form = True
                self.edit_id = card_id
                self.form_question = c["question"]
                self.form_answer = c["answer"]
                self.form_category = c["category"]
                self.form_custom_category = ""
                self.form_use_custom = c["category"] not in DEFAULT_CATEGORIES
                if self.form_use_custom:
                    self.form_custom_category = c["category"]
                self.form_error = ""
                return

    @rx.event
    def close_form(self):
        self.show_form = False
        self.form_error = ""

    @rx.event
    def set_form_question(self, v: str):
        self.form_question = v

    @rx.event
    def set_form_answer(self, v: str):
        self.form_answer = v

    @rx.event
    def set_form_category(self, v: str):
        self.form_category = v

    @rx.event
    def set_form_custom_category(self, v: str):
        self.form_custom_category = v

    @rx.event
    def toggle_use_custom(self):
        self.form_use_custom = not self.form_use_custom

    @rx.event
    def submit_form(self):
        try:
            q = (self.form_question or "").strip()
            a = (self.form_answer or "").strip()
            if not q:
                self.form_error = "Question is required."
                return
            if not a:
                self.form_error = "Answer is required."
                return
            if len(q) > 2000:
                self.form_error = "Question is too long (max 2000 chars)."
                return
            if len(a) > 5000:
                self.form_error = "Answer is too long (max 5000 chars)."
                return
            if self.form_use_custom:
                cat = (self.form_custom_category or "").strip()
                if not cat:
                    self.form_error = "Custom category name is required."
                    return
                if len(cat) > 50:
                    self.form_error = "Category name too long (max 50 chars)."
                    return
            else:
                cat = (self.form_category or "").strip() or "Other"

            if cat not in DEFAULT_CATEGORIES:
                try:
                    existing = self.custom_categories
                    if cat not in existing:
                        self.custom_categories_json = json.dumps(
                            existing + [cat]
                        )
                except Exception as e:
                    logging.exception(f"Error saving custom category: {e}")

            cards = self.cards
            if self.edit_id:
                found = False
                for i, c in enumerate(cards):
                    if c["id"] == self.edit_id:
                        cards[i] = {
                            **c,
                            "question": q,
                            "answer": a,
                            "category": cat,
                        }
                        found = True
                        break
                if not found:
                    self.form_error = "Card no longer exists."
                    return rx.toast.error(
                        "Card not found. It may have been deleted.",
                        duration=3000,
                    )
            else:
                new_card: Flashcard = {
                    "id": str(uuid.uuid4()),
                    "question": q,
                    "answer": a,
                    "category": cat,
                    "difficulty": "intermediate",
                    "times_correct": 0,
                    "times_wrong": 0,
                    "created_at": datetime.datetime.now().isoformat(),
                    "last_wrong_at": "",
                }
                cards.append(new_card)
            self._save_cards(cards)
            self.show_form = False
            self.form_error = ""
            return rx.toast.success("Flashcard saved!", duration=3000)
        except Exception as e:
            logging.exception(f"Error submitting form: {e}")
            self.form_error = "Something went wrong. Please try again."
            return rx.toast.error("Failed to save flashcard.", duration=3000)

    @rx.event
    def confirm_delete(self, card_id: str):
        self.show_delete_confirm = True
        self.delete_target_id = card_id

    @rx.event
    def cancel_delete(self):
        self.show_delete_confirm = False
        self.delete_target_id = ""

    @rx.event
    def delete_card(self):
        try:
            target = self.delete_target_id
            if not target:
                self.show_delete_confirm = False
                return rx.toast.error("No card selected.", duration=3000)
            cards = [c for c in self.cards if c["id"] != target]
            self._save_cards(cards)
            self.show_delete_confirm = False
            self.delete_target_id = ""
            return rx.toast.success("Flashcard deleted.", duration=3000)
        except Exception as e:
            logging.exception(f"Error deleting card: {e}")
            self.show_delete_confirm = False
            self.delete_target_id = ""
            return rx.toast.error("Failed to delete card.", duration=3000)

    @rx.event
    def mark_correct(self, card_id: str):
        try:
            if not card_id:
                return
            cards = self.cards
            found = False
            for i, c in enumerate(cards):
                if c["id"] == card_id:
                    cards[i] = {
                        **c,
                        "times_correct": int(c.get("times_correct", 0)) + 1,
                    }
                    found = True
                    break
            if not found:
                logging.exception(f"mark_correct: card {card_id} not found")
                return
            self._save_cards(cards)
            self._update_streak()
        except Exception as e:
            logging.exception(f"Error marking correct: {e}")

    @rx.event
    def mark_wrong(self, card_id: str):
        try:
            if not card_id:
                return
            cards = self.cards
            now = datetime.datetime.now().isoformat()
            found = False
            for i, c in enumerate(cards):
                if c["id"] == card_id:
                    cards[i] = {
                        **c,
                        "times_wrong": int(c.get("times_wrong", 0)) + 1,
                        "last_wrong_at": now,
                    }
                    found = True
                    break
            if not found:
                logging.exception(f"mark_wrong: card {card_id} not found")
                return
            self._save_cards(cards)
            self._update_streak()
        except Exception as e:
            logging.exception(f"Error marking wrong: {e}")

    def _update_streak(self):
        today = datetime.date.today().isoformat()
        last_date = str(self.last_study_date)
        if last_date == today:
            return
        try:
            yesterday = (
                datetime.date.today() - datetime.timedelta(days=1)
            ).isoformat()
            current_streak = int(self.streak_count)
            if last_date == yesterday:
                current_streak = current_streak + 1
            else:
                current_streak = 1
            self.streak_count = current_streak
        except Exception as e:
            logging.exception(f"Error: {e}")
            self.streak_count = 1
            current_streak = 1

        try:
            longest_val = int(self.longest_streak)
        except Exception:
            logging.exception("Unexpected error")
            longest_val = 0

        if current_streak > longest_val:
            self.longest_streak = current_streak
        self.last_study_date = today

    @rx.event
    def reset_card_stats(self, card_id: str):
        try:
            if not card_id:
                return rx.toast.error("Invalid card.", duration=3000)
            cards = self.cards
            found = False
            for i, c in enumerate(cards):
                if c["id"] == card_id:
                    cards[i] = {
                        **c,
                        "times_correct": 0,
                        "times_wrong": 0,
                        "last_wrong_at": "",
                    }
                    found = True
                    break
            if not found:
                return rx.toast.error("Card not found.", duration=3000)
            self._save_cards(cards)
            return rx.toast.success("Card stats reset.", duration=3000)
        except Exception as e:
            logging.exception(f"Error resetting card stats: {e}")
            return rx.toast.error("Failed to reset card stats.", duration=3000)

    @rx.event
    def reset_all_stats(self):
        try:
            cards = self.cards
            for i, c in enumerate(cards):
                cards[i] = {
                    **c,
                    "times_correct": 0,
                    "times_wrong": 0,
                    "last_wrong_at": "",
                }
            self._save_cards(cards)
            return rx.toast.success("All statistics reset.", duration=3000)
        except Exception as e:
            logging.exception(f"Error resetting all stats: {e}")
            return rx.toast.error("Failed to reset stats.", duration=3000)

    @rx.event
    def delete_all_cards(self):
        try:
            self._save_cards([])
            return rx.toast.success("All flashcards deleted.", duration=3000)
        except Exception as e:
            logging.exception(f"Error deleting all cards: {e}")
            return rx.toast.error("Failed to delete cards.", duration=3000)