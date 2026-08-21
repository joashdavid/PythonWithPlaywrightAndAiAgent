from playwright.sync_api import Page, expect

from .base_page import BasePage


class TournamentPage(BasePage):
    def open(self) -> None:
        self.navigate("Tournament")
        self.expect_route("tournament")

    def expect_current_state(self) -> None:
        expect(self.page.get_by_role("heading", name="Tournament")).to_be_visible()
        active = self.page.get_by_text("No active tournament", exact=True)
        completed = self.page.get_by_text("Tournament Champions", exact=True)
        expect(active.or_(completed)).to_be_visible()
