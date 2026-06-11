import reflex as rx
import json
import csv
import io
import uuid
import datetime
import logging
from flashmaster_development.states.flashcard_state import FlashcardState, Flashcard

UPLOAD_ID = "flashcards_upload"


class IOState(rx.State):
    import_status: str = ""
    import_message: str = ""
    import_added: int = 0
    import_skipped: int = 0
    is_importing: bool = False

    def _set_import_error(self, message: str):
        self.import_status = "error"
        self.import_message = message
        self.is_importing = False

    def _decode_file_text(self, data: bytes) -> str | None:
        try:
            return data.decode("utf-8", errors="replace")
        except Exception:
            logging.exception("Unexpected error")
            return None

    def _parse_json_payload(self, text: str) -> list | None:
        try:
            parsed = json.loads(text)
        except (json.JSONDecodeError, TypeError, ValueError):
            logging.exception("Unexpected error")
            return None
        if not isinstance(parsed, list):
            return None
        return parsed

    def _parse_csv_payload(self, text: str) -> list[dict] | None:
        rows: list[dict] = []
        try:
            reader = csv.DictReader(io.StringIO(text))
            for row in reader:
                if isinstance(row, dict):
                    rows.append(row)
        except Exception:
            logging.exception("Unexpected error")
            return None
        return rows

    def _normalize_card(self, raw: dict) -> Flashcard | None:
        try:
            q = str(raw.get("question", "")).strip()
            a = str(raw.get("answer", "")).strip()
            if not q or not a:
                return None
            return {
                "id": str(raw.get("id") or uuid.uuid4()),
                "question": q,
                "answer": a,
                "category": str(raw.get("category", "Other")).strip()
                or "Other",
                "difficulty": str(raw.get("difficulty", "intermediate")),
                "times_correct": int(raw.get("times_correct", 0) or 0),
                "times_wrong": int(raw.get("times_wrong", 0) or 0),
                "created_at": str(
                    raw.get("created_at") or datetime.datetime.now().isoformat()
                ),
                "last_wrong_at": str(raw.get("last_wrong_at", "") or ""),
            }
        except Exception:
            logging.exception("Unexpected error")
            return None

    @rx.event
    async def export_json(self):
        try:
            fs = await self.get_state(FlashcardState)
            data = json.dumps(fs.cards, indent=2)
            ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            return rx.download(
                data=data, filename=f"flashmaster_export_{ts}.json"
            )
        except Exception as e:
            logging.exception(f"Error exporting JSON: {e}")
            return rx.toast.error("Export failed.", duration=3000)

    @rx.event
    async def export_csv(self):
        try:
            fs = await self.get_state(FlashcardState)
            buf = io.StringIO()
            writer = csv.writer(buf)
            writer.writerow(
                [
                    "id",
                    "question",
                    "answer",
                    "category",
                    "difficulty",
                    "times_correct",
                    "times_wrong",
                    "created_at",
                    "last_wrong_at",
                ]
            )
            for c in fs.cards:
                try:
                    writer.writerow(
                        [
                            c.get("id", ""),
                            c.get("question", ""),
                            c.get("answer", ""),
                            c.get("category", ""),
                            c.get("difficulty", ""),
                            c.get("times_correct", 0),
                            c.get("times_wrong", 0),
                            c.get("created_at", ""),
                            c.get("last_wrong_at", ""),
                        ]
                    )
                except Exception as row_err:
                    logging.exception("Unexpected error")
                    logging.debug(f"Skipping bad CSV export row: {row_err}")
                    continue
            ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            return rx.download(
                data=buf.getvalue(), filename=f"flashmaster_export_{ts}.csv"
            )
        except Exception as e:
            logging.exception(f"Error exporting CSV: {e}")
            return rx.toast.error("Export failed.", duration=3000)

    @rx.event
    async def handle_upload(self, files: list[rx.UploadFile]):
        if not files:
            self._set_import_error("No file selected.")
            return rx.toast.error("No file selected.", duration=3000)

        self.is_importing = True

        data: bytes | None = None
        file = files[0]
        try:
            data = await file.read()
        except Exception:
            logging.exception("Unexpected error")
            data = None
        if data is None:
            self._set_import_error("Could not read uploaded file.")
            return rx.toast.error(
                "Could not read uploaded file.", duration=4000
            )

        text = self._decode_file_text(data)
        if text is None:
            self._set_import_error("Could not decode file as UTF-8 text.")
            return rx.toast.error(
                "Could not decode file as UTF-8 text.", duration=4000
            )

        name = (getattr(file, "name", "") or "").lower()
        new_cards: list[Flashcard] = []

        if name.endswith(".json"):
            parsed = None
            try:
                parsed = json.loads(text)
            except (json.JSONDecodeError, TypeError, ValueError):
                logging.exception("Unexpected error")
                self._set_import_error(
                    "Invalid JSON file. Expected an array of flashcard objects."
                )
                return rx.toast.error("Invalid JSON file.", duration=4000)
            if not isinstance(parsed, list):
                self._set_import_error(
                    "Invalid JSON file. Expected an array of flashcard objects."
                )
                return rx.toast.error("Invalid JSON file.", duration=4000)
            for raw in parsed:
                if not isinstance(raw, dict):
                    continue
                norm = self._normalize_card(raw)
                if norm:
                    new_cards.append(norm)
        elif name.endswith(".csv"):
            rows = self._parse_csv_payload(text)
            if rows is None:
                self._set_import_error("Invalid CSV file.")
                return rx.toast.error("Invalid CSV file.", duration=4000)
            for row in rows:
                norm = self._normalize_card(row)
                if norm:
                    new_cards.append(norm)
        else:
            self._set_import_error("Unsupported file type. Use .json or .csv.")
            return rx.toast.error(
                "Unsupported file. Use .json or .csv.", duration=4000
            )

        if not new_cards:
            self._set_import_error("No valid flashcards found in file.")
            return rx.toast.error("No valid flashcards found.", duration=4000)

        try:
            fs = await self.get_state(FlashcardState)
            existing = list(fs.cards)
            existing_keys = {
                (c["question"].strip().lower(), c["category"].strip().lower())
                for c in existing
            }
            existing_ids = {c["id"] for c in existing}
            added = 0
            skipped = 0
            for c in new_cards:
                key = (
                    c["question"].strip().lower(),
                    c["category"].strip().lower(),
                )
                if key in existing_keys or c["id"] in existing_ids:
                    skipped += 1
                    continue
                existing.append(c)
                existing_keys.add(key)
                existing_ids.add(c["id"])
                added += 1
            fs._save_cards(existing)

            existing_custom = list(fs.custom_categories)
            from flashmaster_development.states.flashcard_state import DEFAULT_CATEGORIES

            for c in new_cards:
                cat = c["category"]
                if (
                    cat
                    and cat not in DEFAULT_CATEGORIES
                    and cat not in existing_custom
                ):
                    existing_custom.append(cat)
            fs.custom_categories_json = json.dumps(existing_custom)

            self.import_added = added
            self.import_skipped = skipped
            self.import_status = "success"
            self.import_message = (
                f"Imported {added} new cards. Skipped {skipped} duplicates."
            )
            self.is_importing = False
            return rx.toast.success(
                f"Imported {added} new cards.", duration=4000
            )
        except (ValueError, TypeError, json.JSONDecodeError):
            logging.exception("Unexpected error")
            self._set_import_error("Import failed.")
            return rx.toast.error("Import failed.", duration=4000)
        except Exception:
            logging.exception("Unexpected error")
            self._set_import_error("Import failed.")
            return rx.toast.error("Import failed.", duration=4000)

    @rx.event
    def clear_import_status(self):
        self.import_status = ""
        self.import_message = ""
        self.import_added = 0
        self.import_skipped = 0