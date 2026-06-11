import reflex as rx
import random
from flashmaster_development.states.flashcard_state import FlashcardState, Flashcard


REVIEW_MODES: list[dict[str, str]] = [
    {
        "id": "normal",
        "label": "Normal Review",
        "description": "Review all cards in a category in order.",
        "icon": "book-open",
    },
    {
        "id": "spaced",
        "label": "Spaced Repetition",
        "description": "Prioritizes least-reviewed and weakest cards.",
        "icon": "alarm-clock",
    },
    {
        "id": "weak",
        "label": "Weak Topics Only",
        "description": "Cards with accuracy below 60%.",
        "icon": "trending-down",
    },
    {
        "id": "recent_wrong",
        "label": "Recently Incorrect",
        "description": "Cards you got wrong most recently.",
        "icon": "history",
    },
    {
        "id": "subject",
        "label": "Subject-wise Practice",
        "description": "Focused practice on the chosen subject.",
        "icon": "graduation-cap",
    },
    {
        "id": "mixed",
        "label": "Mixed Placement Mode",
        "description": "Random mix across all subjects (interview style).",
        "icon": "shuffle",
    },
]


class StudyState(rx.State):
    selected_category: str = "All"
    review_mode: str = "normal"
    session_started: bool = False
    session_card_ids: list[str] = []
    current_index: int = 0
    show_answer: bool = False
    correct_count: int = 0
    wrong_count: int = 0
    skipped_count: int = 0
    shuffle: bool = True
    mixed_size: int = 20

    @rx.var
    def total_reviewed(self) -> int:
        return self.correct_count + self.wrong_count

    @rx.var
    def review_modes(self) -> list[dict[str, str]]:
        return REVIEW_MODES

    @rx.var
    def review_mode_requires_category(self) -> bool:
        return self.review_mode in ("normal", "subject")

    @rx.var
    def review_mode_label(self) -> str:
        for m in REVIEW_MODES:
            if m["id"] == self.review_mode:
                return m["label"]
        return "Normal Review"

    @rx.event
    async def handle_key(self, key: str):
        if not self.session_started:
            return
        if key == " " or key == "Space" or key == "Spacebar":
            self.show_answer = not self.show_answer
        elif key == "ArrowRight":
            if self.show_answer:
                async for x in self._mark_correct_internal():
                    yield x
        elif key == "ArrowLeft":
            if self.show_answer:
                async for x in self._mark_wrong_internal():
                    yield x

    async def _mark_correct_internal(self):
        cards = await self.session_cards
        if 0 <= self.current_index < len(cards):
            card_id = cards[self.current_index]["id"]
            fs = await self.get_state(FlashcardState)
            fs.mark_correct(card_id)
            self.correct_count += 1
            self._advance()
        if False:
            yield

    async def _mark_wrong_internal(self):
        cards = await self.session_cards
        if 0 <= self.current_index < len(cards):
            card_id = cards[self.current_index]["id"]
            fs = await self.get_state(FlashcardState)
            fs.mark_wrong(card_id)
            self.wrong_count += 1
            self._advance()
        if False:
            yield

    @rx.var
    async def session_cards(self) -> list[Flashcard]:
        fs = await self.get_state(FlashcardState)
        cards = list(fs.cards)
        if self.selected_category != "All":
            cards = [
                c for c in cards if c["category"] == self.selected_category
            ]
        id_set = set(self.session_card_ids)
        result = [c for c in cards if c["id"] in id_set]
        result.sort(
            key=lambda c: (
                self.session_card_ids.index(c["id"])
                if c["id"] in self.session_card_ids
                else 0
            )
        )
        return result

    @rx.var
    async def current_card(self) -> Flashcard:
        cards = await self.session_cards
        if 0 <= self.current_index < len(cards):
            return cards[self.current_index]
        return Flashcard(
            id="",
            question="",
            answer="",
            category="",
            difficulty="",
            times_correct=0,
            times_wrong=0,
            created_at="",
            last_wrong_at="",
        )

    @rx.var
    async def total_in_session(self) -> int:
        return len(await self.session_cards)

    @rx.var
    async def progress_percent(self) -> float:
        total = await self.total_in_session
        if total == 0:
            return 0.0
        return min((self.current_index + 1) / total * 100, 100.0)

    @rx.var
    async def is_session_complete(self) -> bool:
        total = await self.total_in_session
        return (
            self.session_started and total > 0 and self.current_index >= total
        )

    @rx.var
    async def session_accuracy(self) -> float:
        reviewed = self.correct_count + self.wrong_count
        if reviewed == 0:
            return 0.0
        return self.correct_count / reviewed * 100

    @rx.var
    async def available_categories(self) -> list[str]:
        fs = await self.get_state(FlashcardState)
        return ["All"] + fs.all_category_options

    @rx.event
    def set_category(self, value: str):
        self.selected_category = value

    @rx.event
    def set_review_mode(self, value: str):
        self.review_mode = value
        if value == "subject" and self.selected_category == "All":
            self.selected_category = "Java"

    @rx.event
    def toggle_shuffle(self):
        self.shuffle = not self.shuffle

    def _filter_cards_by_mode(self, cards: list[Flashcard]) -> list[Flashcard]:
        mode = self.review_mode
        if mode == "normal":
            if self.selected_category != "All":
                return [
                    c for c in cards if c["category"] == self.selected_category
                ]
            return list(cards)
        if mode == "subject":
            return [c for c in cards if c["category"] == self.selected_category]
        if mode == "weak":
            result = []
            for c in cards:
                reviews = c["times_correct"] + c["times_wrong"]
                if reviews == 0:
                    continue
                acc = c["times_correct"] / reviews * 100
                if acc < 60:
                    result.append(c)
            return result
        if mode == "recent_wrong":
            with_wrong = [c for c in cards if c.get("last_wrong_at", "")]
            with_wrong.sort(
                key=lambda c: c.get("last_wrong_at", ""), reverse=True
            )
            if with_wrong:
                return with_wrong[:30]
            fallback = [
                c
                for c in cards
                if c["times_wrong"] > c["times_correct"]
                and (c["times_wrong"] + c["times_correct"]) > 0
            ]
            fallback.sort(
                key=lambda c: c["times_wrong"] - c["times_correct"],
                reverse=True,
            )
            return fallback[:30]
        if mode == "spaced":
            ranked = sorted(
                cards,
                key=lambda c: (
                    c["times_correct"] + c["times_wrong"],
                    -(c["times_wrong"] - c["times_correct"]),
                ),
            )
            return ranked
        if mode == "mixed":
            cats: dict[str, list[Flashcard]] = {}
            for c in cards:
                cats.setdefault(c["category"], []).append(c)
            picked: list[Flashcard] = []
            cat_lists = list(cats.values())
            for lst in cat_lists:
                random.shuffle(lst)
            i = 0
            while len(picked) < self.mixed_size and any(cat_lists):
                lst = cat_lists[i % len(cat_lists)]
                if lst:
                    picked.append(lst.pop())
                else:
                    cat_lists.pop(i % max(len(cat_lists), 1))
                    if not cat_lists:
                        break
                    continue
                i += 1
            random.shuffle(picked)
            return picked
        return list(cards)

    async def _initialize_session(self) -> bool:
        try:
            fs = await self.get_state(FlashcardState)
            all_cards = list(fs.cards)
            if not all_cards:
                return False
            cards = self._filter_cards_by_mode(all_cards)
            if not cards:
                return False
            ids = [c["id"] for c in cards if c.get("id")]
            ids = list(dict.fromkeys(ids))
            if not ids:
                return False
            if self.shuffle and self.review_mode not in (
                "spaced",
                "recent_wrong",
            ):
                random.shuffle(ids)
            self.session_card_ids = ids
            self.current_index = 0
            self.show_answer = False
            self.correct_count = 0
            self.wrong_count = 0
            self.skipped_count = 0
            self.session_started = True
            return True
        except Exception as e:
            import logging

            logging.exception(f"Error initializing session: {e}")
            return False

    @rx.event
    async def start_subject_session(self, subject: str):
        self.review_mode = "subject"
        self.selected_category = subject
        self.shuffle = True
        ok = await self._initialize_session()
        if not ok:
            return rx.toast.error(
                "No flashcards available for this subject.", duration=3000
            )
        return rx.redirect("/study")

    @rx.event
    async def start_mode_session(self, mode: str):
        self.review_mode = mode
        if mode == "normal":
            self.selected_category = "All"
        elif mode == "mixed":
            self.selected_category = "All"
        self.shuffle = True
        ok = await self._initialize_session()
        if not ok:
            return rx.toast.error(
                "No flashcards available for this mode.", duration=3000
            )
        return rx.redirect("/study")

    @rx.event
    async def start_session(self):
        ok = await self._initialize_session()
        if not ok:
            return rx.toast.error(
                "No flashcards available for this mode.", duration=3000
            )

    @rx.event
    def reveal_answer(self):
        self.show_answer = True

    @rx.event
    def hide_answer(self):
        self.show_answer = False

    @rx.event
    def toggle_flip(self):
        self.show_answer = not self.show_answer

    @rx.event
    async def mark_correct(self):
        try:
            cards = await self.session_cards
            if 0 <= self.current_index < len(cards):
                card_id = cards[self.current_index].get("id", "")
                if not card_id:
                    self._advance()
                    return
                fs = await self.get_state(FlashcardState)
                fs.mark_correct(card_id)
                self.correct_count += 1
                self._advance()
        except Exception as e:
            import logging

            logging.exception(f"Error in mark_correct: {e}")
            self._advance()

    @rx.event
    async def mark_wrong(self):
        try:
            cards = await self.session_cards
            if 0 <= self.current_index < len(cards):
                card_id = cards[self.current_index].get("id", "")
                if not card_id:
                    self._advance()
                    return
                fs = await self.get_state(FlashcardState)
                fs.mark_wrong(card_id)
                self.wrong_count += 1
                self._advance()
        except Exception as e:
            import logging

            logging.exception(f"Error in mark_wrong: {e}")
            self.wrong_count += 1
            self._advance()

    @rx.event
    def skip_card(self):
        self.skipped_count += 1
        self._advance()

    @rx.event
    def previous_card(self):
        if self.current_index > 0:
            self.current_index -= 1
            self.show_answer = False

    @rx.event
    def next_card(self):
        self._advance()

    def _advance(self):
        self.current_index += 1
        self.show_answer = False

    @rx.event
    def end_session(self):
        self.session_started = False
        self.current_index = 0
        self.show_answer = False
        self.session_card_ids = []

    @rx.event
    async def restart_session(self):
        ok = await self._initialize_session()
        if not ok:
            return rx.toast.error(
                "No flashcards available for this mode.", duration=3000
            )