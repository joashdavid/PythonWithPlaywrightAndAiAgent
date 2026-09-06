import re

from playwright.sync_api import Page, expect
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
        expect(self.page.get_by_role("heading", name="Manual Creation")).to_be_visible()
        expect(self.page.get_by_role("heading", name="Random Generation")).to_be_visible()
        expect(self.page.get_by_role("button", name="Random Opponent")).to_be_visible()
        expect(self.page.get_by_role("button", name="Generate All Teams")).to_be_visible()

    def select_player_for_team(self, player_name1: str, player_name2: str) -> None:
        player_1_select = self.page.locator("#man-p1")
        player_2_select = self.page.locator("#man-p2")
        self._select_player(player_1_select, player_name1)
        self._select_player(player_2_select, player_name2)
        self.page.get_by_role("button", name="Create Team").click()
        expect(self.page.get_by_text("Team created", exact=True)).to_be_visible()
        self.expect_team_members(player_name1, player_name2)

    @staticmethod
    def _select_player(select, player_name: str) -> None:
        expect(select).to_be_visible()
        option = select.get_by_role("option", name=player_name, exact=True)
        expect(option).to_have_count(1)
        player_id = option.get_attribute("value")
        if not player_id:
            raise AssertionError(f"Player option has no value: {player_name}")
        select.select_option(value=player_id)

    def expect_team_members(self, player_name1: str, player_name2: str) -> None:
        team_card = self.page.locator("div.glass-card").filter(
            has=self.page.get_by_role("heading", name=re.compile(r"^Team \d+$"))
        ).filter(
            has=self.page.get_by_text(player_name1, exact=True)
        ).filter(
            has=self.page.get_by_text(player_name2, exact=True)
        )
        expect(team_card).to_have_count(1)
        expect(team_card.get_by_text(player_name1, exact=True)).to_be_visible()
        expect(team_card.get_by_text(player_name2, exact=True)).to_be_visible()

    def clear_all_teams(self) -> None:
        self.page.get_by_role("main").get_by_role(
            "button", name=re.compile(r"Clear$")
        ).click()
        self.page.get_by_role("button", name="Clear", exact=True).click()
        expect(self.page.get_by_text("Teams cleared", exact=True)).to_be_visible()
