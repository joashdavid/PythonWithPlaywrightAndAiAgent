from playwright.sync_api import Page, expect

from .base_page import BasePage


class RulesPage(BasePage):
    def open(self) -> None:
        self.navigate("Rules")
        self.expect_route("rules")

    def select_pool(self) -> None:
        self.page.get_by_role("heading", name="8-BALL POOL").click()

    def search(self, term: str) -> None:
        self.page.get_by_role("textbox", name="Search rules...").fill(term)

    def expect_rulebook(self) -> None:
        expect(self.page.get_by_role("heading", name="RULEBOOK")).to_be_visible()
        expect(self.page.get_by_role("heading", name="SNOOKER")).to_be_visible()