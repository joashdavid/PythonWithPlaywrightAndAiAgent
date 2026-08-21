from playwright.sync_api import Page

from .base_page import BasePage


class TeamsPage(BasePage):
    def open(self) -> None:
        self.navigate("Teams")
        self.expect_route("teams")

    def create_team(self) -> None:
        self.page.get_by_role("button", name="+ Create Team").click()

    def open_start_tournament(self) -> None:
        self.page.get_by_role("button", name="Or Start a Singles Tournament").click()

    def expect_creation_options(self) -> None:
        from playwright.sync_api import expect

        expect(self.page.get_by_role("heading", name="Manual Creation")).to_be_visible()
        expect(self.page.get_by_role("heading", name="Random Generation")).to_be_visible()
        expect(self.page.get_by_role("button", name="Random Opponent")).to_be_visible()
        expect(self.page.get_by_role("button", name="Generate All Teams")).to_be_visible()
