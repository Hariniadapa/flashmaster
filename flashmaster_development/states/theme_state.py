import reflex as rx


class ThemeState(rx.State):
    # Stored as a short string in localStorage so the theme persists across
    # refreshes and is synced across browser tabs.
    theme_pref: str = rx.LocalStorage("light", name="flashmaster_theme")

    @rx.var
    def dark_mode(self) -> bool:
        return self.theme_pref == "dark"

    @rx.event
    def toggle_dark_mode(self):
        self.theme_pref = "light" if self.theme_pref == "dark" else "dark"

    @rx.event
    def set_dark(self):
        self.theme_pref = "dark"

    @rx.event
    def set_light(self):
        self.theme_pref = "light"