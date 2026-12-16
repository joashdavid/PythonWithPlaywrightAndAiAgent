import re

from playwright.sync_api import Page, expect

from utils.config import BASE_URL

from .base_page import BasePage


class HomePage(BasePage):
    def open(self) -> None:
        self.page.goto(BASE_URL)
        self.expect_route("home")

    def expect_public(self) -> None:
        expect(self.page.get_by_role("heading", name="Snooker Manager")).to_be_visible()
        expect(self.page.get_by_text("Statistics Locked", exact=True)).to_be_visible()

    def expect_authenticated(self) -> None:
        expect(self.page.get_by_role("heading", name="Snooker Manager")).to_be_visible()
        expect(self.page.get_by_role("button", name="Admin Dashboard")).to_be_visible()
        expect(self.page.get_by_role("button", name="View Rules")).to_be_visible()
        expect(self.page.get_by_text("Players", exact=True).first).to_be_visible()
        expect(self.page.get_by_text("Teams", exact=True).first).to_be_visible()
        expect(self.page.get_by_text("Matches", exact=True)).to_be_visible()
        expect(self.page.get_by_text(re.compile(r"^(Completed|Not Started)$"))).to_be_visible()
        expect(self.page.get_by_text("Latest Champion", exact=True).first).to_be_visible()
        expect(self.page.get_by_text("Not Started", exact=True)).to_be_visible()
        # champion_card = self.page.get_by_text("Latest Champion", exact=True)
        # no_champion_state = self.page.get_by_text("Not Started", exact=True)
        # expect(champion_card.or_(no_champion_state)).to_be_visible()
    def logout(self) -> None:
        logout = self.page.get_by_role("button", name="Logout")
        if logout.is_visible():
            logout.click()
            return

        account_menu = self.page.get_by_role("navigation").get_by_role("button")
        account_menu.click()
        self.page.get_by_role("button", name="Logout").click()