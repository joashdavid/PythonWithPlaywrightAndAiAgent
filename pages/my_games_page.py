from playwright.sync_api import Page, expect

from .base_page import BasePage


class MyGamesPage(BasePage):
    def open(self) -> None:
        self.navigate("My Games")
        self.expect_route("my-games")

    def record_game(self) -> None:
        self.page.get_by_role("button", name="+ Record Game").click()

    def save_game(self) -> None:
        self.page.get_by_role("button", name="Save Game").click()

    def expect_empty_state(self) -> None:
        expect(self.page.get_by_role("heading", name="My Games")).to_be_visible()
        expect(self.page.get_by_text("Games Played", exact=True)).to_be_visible()
        expect(self.page.get_by_text("Wins", exact=True)).to_be_visible()
        expect(self.page.get_by_text("Losses", exact=True)).to_be_visible()
        expect(self.page.get_by_text("Win Rate", exact=True)).to_be_visible()
        expect(self.page.get_by_text("No games recorded yet.", exact=True)).to_be_visible()