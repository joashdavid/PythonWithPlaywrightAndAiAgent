from playwright.sync_api import Page, expect

from .base_page import BasePage


class HistoryPage(BasePage):
    def open(self) -> None:
        self.navigate("History")
        self.expect_route("history")

    def expect_completed_tournament(self) -> None:
        expect(self.page.get_by_role("heading", name="Tournament History")).to_be_visible()
        expect(self.page.get_by_text("completed tournaments", exact=False)).to_be_visible()