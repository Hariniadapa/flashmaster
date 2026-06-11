import reflex as rx
from flashmaster_development.states.theme_state import ThemeState
from flashmaster_development.states.flashcard_state import FlashcardState
from flashmaster_development.states.io_state import IOState, UPLOAD_ID


class SettingsState(rx.State):
    show_reset_confirm: bool = False
    show_delete_all_confirm: bool = False

    @rx.event
    def open_reset(self):
        self.show_reset_confirm = True

    @rx.event
    def cancel_reset(self):
        self.show_reset_confirm = False

    @rx.event
    async def confirm_reset(self):
        try:
            fs = await self.get_state(FlashcardState)
            fs.reset_all_stats()
            self.show_reset_confirm = False
            return rx.toast.success(
                "All statistics have been reset.", duration=3000
            )
        except Exception as e:
            import logging

            logging.exception(f"Error confirming reset: {e}")
            self.show_reset_confirm = False
            return rx.toast.error("Failed to reset statistics.", duration=3000)

    @rx.event
    def open_delete_all(self):
        self.show_delete_all_confirm = True

    @rx.event
    def cancel_delete_all(self):
        self.show_delete_all_confirm = False

    @rx.event
    async def confirm_delete_all(self):
        try:
            fs = await self.get_state(FlashcardState)
            fs.delete_all_cards()
            self.show_delete_all_confirm = False
            return rx.toast.success("All flashcards deleted.", duration=3000)
        except Exception as e:
            import logging

            logging.exception(f"Error deleting all cards: {e}")
            self.show_delete_all_confirm = False
            return rx.toast.error("Failed to delete cards.", duration=3000)

    @rx.event
    async def reload_samples(self):
        try:
            fs = await self.get_state(FlashcardState)
            fs.load_sample_cards()
            return rx.toast.success("Sample flashcards loaded.", duration=3000)
        except Exception as e:
            import logging

            logging.exception(f"Error loading samples: {e}")
            return rx.toast.error("Failed to load samples.", duration=3000)


def setting_row(
    icon: str,
    title: str,
    description: str,
    action: rx.Component,
    icon_color: str = "text-blue-600 dark:text-blue-400",
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name=f"h-5 w-5 {icon_color}"),
            class_name="h-10 w-10 rounded-lg bg-blue-50 dark:bg-blue-950 flex items-center justify-center shrink-0",
        ),
        rx.el.div(
            rx.el.p(
                title,
                class_name="text-sm font-bold text-gray-900 dark:text-white",
            ),
            rx.el.p(
                description,
                class_name="text-xs text-gray-600 dark:text-gray-400 mt-0.5",
            ),
            class_name="flex-1 min-w-0",
        ),
        rx.el.div(action, class_name="ml-auto shrink-0"),
        class_name="flex items-start sm:items-center gap-4 p-5 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
    )


def confirm_modal(
    show: rx.Var,
    on_cancel,
    on_confirm,
    title: str,
    description: str,
    confirm_label: str,
    icon: str,
) -> rx.Component:
    return rx.cond(
        show,
        rx.el.div(
            rx.el.div(
                on_click=on_cancel,
                class_name="fixed inset-0 bg-black/50 z-40",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        icon,
                        class_name="h-6 w-6 text-red-600 dark:text-red-400",
                    ),
                    class_name="h-12 w-12 rounded-full bg-red-100 dark:bg-red-950/40 flex items-center justify-center mb-4",
                ),
                rx.el.h2(
                    title,
                    class_name="text-lg font-bold text-gray-900 dark:text-white mb-2",
                ),
                rx.el.p(
                    description,
                    class_name="text-sm text-gray-600 dark:text-gray-400 mb-6",
                ),
                rx.el.div(
                    rx.el.button(
                        "Cancel",
                        on_click=on_cancel,
                        class_name="px-5 py-2.5 rounded-xl bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-sm font-semibold hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors",
                    ),
                    rx.el.button(
                        confirm_label,
                        on_click=on_confirm,
                        class_name="px-5 py-2.5 rounded-xl bg-red-600 hover:bg-red-700 text-white text-sm font-semibold transition-colors",
                    ),
                    class_name="flex items-center justify-end gap-3",
                ),
                class_name="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-full max-w-md bg-white dark:bg-gray-900 rounded-2xl border border-gray-200 dark:border-gray-800 p-6 z-50",
            ),
        ),
        rx.fragment(),
    )


def settings_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Settings",
                    class_name="text-3xl font-bold text-gray-900 dark:text-white",
                ),
                rx.el.p(
                    "Customize your FlashMaster experience.",
                    class_name="text-gray-600 dark:text-gray-400 mt-1",
                ),
                class_name="mb-8",
            ),
            rx.el.div(
                rx.el.h2(
                    "Appearance",
                    class_name="text-sm font-bold text-gray-500 dark:text-gray-400 uppercase tracking-wide mb-3",
                ),
                setting_row(
                    rx.cond(ThemeState.dark_mode, "moon", "sun"),
                    "Dark mode",
                    "Toggle between light and dark theme.",
                    rx.el.button(
                        rx.cond(
                            ThemeState.dark_mode,
                            rx.el.div(
                                class_name="absolute right-1 top-1 h-4 w-4 rounded-full bg-white transition-all",
                            ),
                            rx.el.div(
                                class_name="absolute left-1 top-1 h-4 w-4 rounded-full bg-white transition-all",
                            ),
                        ),
                        on_click=ThemeState.toggle_dark_mode,
                        class_name=rx.cond(
                            ThemeState.dark_mode,
                            "relative h-6 w-11 rounded-full bg-blue-600 transition-colors",
                            "relative h-6 w-11 rounded-full bg-gray-300 transition-colors",
                        ),
                    ),
                ),
                class_name="mb-8",
            ),
            rx.el.div(
                rx.el.h2(
                    "Data management",
                    class_name="text-sm font-bold text-gray-500 dark:text-gray-400 uppercase tracking-wide mb-3",
                ),
                rx.el.div(
                    setting_row(
                        "database",
                        "Load sample flashcards",
                        "Reset to the default placement preparation flashcards.",
                        rx.el.button(
                            rx.icon("refresh-cw", class_name="h-4 w-4"),
                            "Load samples",
                            on_click=SettingsState.reload_samples,
                            class_name="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-sm font-semibold hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors",
                        ),
                    ),
                    setting_row(
                        "download",
                        "Export as JSON",
                        "Download all flashcards and review history as a JSON file.",
                        rx.el.button(
                            rx.icon("file-json", class_name="h-4 w-4"),
                            "Export JSON",
                            on_click=IOState.export_json,
                            class_name="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-sm font-semibold transition-colors",
                        ),
                    ),
                    setting_row(
                        "table",
                        "Export as CSV",
                        "Download all flashcards in CSV format for spreadsheets.",
                        rx.el.button(
                            rx.icon("file-spreadsheet", class_name="h-4 w-4"),
                            "Export CSV",
                            on_click=IOState.export_csv,
                            class_name="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 border border-gray-200 dark:border-gray-700 text-sm font-semibold hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors",
                        ),
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                rx.icon(
                                    "upload",
                                    class_name="h-5 w-5 text-blue-600 dark:text-blue-400",
                                ),
                                class_name="h-10 w-10 rounded-lg bg-blue-50 dark:bg-blue-950 flex items-center justify-center shrink-0",
                            ),
                            rx.el.div(
                                rx.el.p(
                                    "Import flashcards",
                                    class_name="text-sm font-bold text-gray-900 dark:text-white",
                                ),
                                rx.el.p(
                                    "Upload a .json or .csv file. Duplicates (same question + category) are skipped.",
                                    class_name="text-xs text-gray-600 dark:text-gray-400 mt-0.5",
                                ),
                                class_name="flex-1 min-w-0",
                            ),
                            class_name="flex items-start gap-4 mb-4",
                        ),
                        rx.upload.root(
                            rx.el.div(
                                rx.icon(
                                    "cloud-upload",
                                    class_name="h-8 w-8 text-gray-400 mb-2",
                                ),
                                rx.el.p(
                                    "Drop file here or click to browse",
                                    class_name="text-sm font-semibold text-gray-700 dark:text-gray-300",
                                ),
                                rx.el.p(
                                    "Supports .json and .csv",
                                    class_name="text-xs text-gray-500 dark:text-gray-400 mt-1",
                                ),
                                class_name="flex flex-col items-center justify-center py-6",
                            ),
                            id=UPLOAD_ID,
                            accept={
                                "application/json": [".json"],
                                "text/csv": [".csv"],
                            },
                            multiple=False,
                            max_files=1,
                            on_drop=IOState.handle_upload(
                                rx.upload_files(upload_id=UPLOAD_ID)
                            ),
                            class_name="w-full border-2 border-dashed border-gray-300 dark:border-gray-700 rounded-xl hover:border-blue-400 dark:hover:border-blue-600 transition-colors cursor-pointer",
                        ),
                        rx.cond(
                            IOState.import_status == "success",
                            rx.el.div(
                                rx.icon("circle-check", class_name="h-4 w-4"),
                                rx.el.span(
                                    IOState.import_message,
                                    class_name="text-sm font-medium",
                                ),
                                rx.el.button(
                                    rx.icon("x", class_name="h-3.5 w-3.5"),
                                    on_click=IOState.clear_import_status,
                                    class_name="ml-auto p-1 rounded hover:bg-green-200 dark:hover:bg-green-900",
                                ),
                                class_name="flex items-center gap-2 p-3 mt-3 rounded-xl bg-green-50 dark:bg-green-950/30 text-green-700 dark:text-green-400 border border-green-200 dark:border-green-900",
                            ),
                            rx.cond(
                                IOState.import_status == "error",
                                rx.el.div(
                                    rx.icon(
                                        "triangle-alert",
                                        class_name="h-4 w-4",
                                    ),
                                    rx.el.span(
                                        IOState.import_message,
                                        class_name="text-sm font-medium",
                                    ),
                                    rx.el.button(
                                        rx.icon("x", class_name="h-3.5 w-3.5"),
                                        on_click=IOState.clear_import_status,
                                        class_name="ml-auto p-1 rounded hover:bg-red-200 dark:hover:bg-red-900",
                                    ),
                                    class_name="flex items-center gap-2 p-3 mt-3 rounded-xl bg-red-50 dark:bg-red-950/30 text-red-700 dark:text-red-400 border border-red-200 dark:border-red-900",
                                ),
                                rx.fragment(),
                            ),
                        ),
                        class_name="p-5 rounded-2xl bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800",
                    ),
                    class_name="flex flex-col gap-3",
                ),
                class_name="mb-8",
            ),
            rx.el.div(
                rx.el.h2(
                    "Danger zone",
                    class_name="text-sm font-bold text-red-600 dark:text-red-400 uppercase tracking-wide mb-3",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.icon(
                                "rotate-ccw",
                                class_name="h-5 w-5 text-red-600 dark:text-red-400",
                            ),
                            class_name="h-10 w-10 rounded-lg bg-red-100 dark:bg-red-950/40 flex items-center justify-center shrink-0",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "Reset all statistics",
                                class_name="text-sm font-bold text-gray-900 dark:text-white",
                            ),
                            rx.el.p(
                                "Clear all correct/wrong counts. Flashcards will be kept.",
                                class_name="text-xs text-gray-600 dark:text-gray-400 mt-0.5",
                            ),
                            class_name="flex-1 min-w-0",
                        ),
                        rx.el.button(
                            "Reset stats",
                            on_click=SettingsState.open_reset,
                            class_name="ml-auto inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-red-50 dark:bg-red-950/30 text-red-700 dark:text-red-400 border border-red-200 dark:border-red-900 text-sm font-semibold hover:bg-red-100 dark:hover:bg-red-950/50 transition-colors",
                        ),
                        class_name="flex items-start sm:items-center gap-4 p-5 rounded-2xl bg-white dark:bg-gray-900 border border-red-200 dark:border-red-900",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.icon(
                                "trash-2",
                                class_name="h-5 w-5 text-red-600 dark:text-red-400",
                            ),
                            class_name="h-10 w-10 rounded-lg bg-red-100 dark:bg-red-950/40 flex items-center justify-center shrink-0",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "Delete all flashcards",
                                class_name="text-sm font-bold text-gray-900 dark:text-white",
                            ),
                            rx.el.p(
                                "Permanently remove every flashcard and all review history.",
                                class_name="text-xs text-gray-600 dark:text-gray-400 mt-0.5",
                            ),
                            class_name="flex-1 min-w-0",
                        ),
                        rx.el.button(
                            rx.icon("trash-2", class_name="h-4 w-4"),
                            "Delete all",
                            on_click=SettingsState.open_delete_all,
                            class_name="ml-auto inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-red-600 hover:bg-red-700 text-white text-sm font-semibold transition-colors",
                        ),
                        class_name="flex items-start sm:items-center gap-4 p-5 rounded-2xl bg-white dark:bg-gray-900 border border-red-200 dark:border-red-900",
                    ),
                    class_name="flex flex-col gap-3",
                ),
                class_name="mb-8",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "info",
                        class_name="h-4 w-4 text-blue-600 dark:text-blue-400",
                    ),
                    rx.el.p(
                        "FlashMaster v1.0 — Built for placement success.",
                        class_name="text-xs text-gray-600 dark:text-gray-400",
                    ),
                    class_name="flex items-center gap-2",
                ),
                class_name="p-4 rounded-xl bg-blue-50 dark:bg-blue-950/20 border border-blue-200 dark:border-blue-900",
            ),
            class_name="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 py-10 w-full min-w-0",
        ),
        confirm_modal(
            SettingsState.show_reset_confirm,
            SettingsState.cancel_reset,
            SettingsState.confirm_reset,
            "Reset all statistics?",
            "All correct and wrong answer counts will be cleared. Your flashcards will not be deleted. This cannot be undone.",
            "Reset stats",
            "rotate-ccw",
        ),
        confirm_modal(
            SettingsState.show_delete_all_confirm,
            SettingsState.cancel_delete_all,
            SettingsState.confirm_delete_all,
            "Delete all flashcards?",
            "This will permanently delete every flashcard and all review history. This action cannot be undone.",
            "Delete everything",
            "triangle-alert",
        ),
    )