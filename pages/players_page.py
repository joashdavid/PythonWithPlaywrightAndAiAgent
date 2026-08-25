import re

from playwright.sync_api import Page, expect

from .base_page import BasePage


class PlayersPage(BasePage):
    def open(self) -> None:
        self.navigate("Players")
        self.expect_route("players")

    def add_player(self) -> None:
        self.page.get_by_role("button", name="+ Add Player").click()

    def save(self) -> None:
        self.page.get_by_role("button", name="Save").click()

    def fill_player(self, first_name: str, last_name: str, age: int) -> None:
        self.page.get_by_role("textbox", name="First Name").fill(first_name)
        self.page.get_by_role("textbox", name="Last Name").fill(last_name)
        self.page.get_by_role("spinbutton", name="Age").fill(str(age))

    def view_first(self) -> None:
        self.page.get_by_role("button", name="View").first.click()

    def edit_first(self) -> None:
        self.page.get_by_role("button", name="Edit").first.click()

    def delete_first(self) -> None:
        self.page.get_by_role("button", name="Delete").first.click()

    def close_dialog(self) -> None:
        self.page.get_by_role("button").filter(has_text="").last.click()

    def first_player_name(self) -> str:
        return self.page.get_by_role("heading", level=3).first.inner_text()

    def expect_list(self) -> None:
        expect(self.page.get_by_role("heading", name="Players")).to_be_visible()
        expect(self.page.get_by_role("button", name="+ Add Player")).to_be_visible()
        expect(self.page.get_by_role("button", name="View").first).to_be_visible()
        expect(self.page.get_by_role("button", name="Edit").first).to_be_visible()
        expect(self.page.get_by_role("button", name="Delete").first).to_be_visible()

    def delete_player_detail(self,first_name: str) -> None:
        player_heading = self.page.get_by_role(
            "heading", name=re.compile(rf"^{re.escape(first_name)}(?:\s|$)")
        ).first
        player_card = player_heading.locator(
            "xpath=ancestor::div[.//button[normalize-space()='Delete']][1]"
        )
        player_card.get_by_role("button", name="Delete").click()
        self.page.get_by_role("heading", name="Delete Player?").locator("..").get_by_role(
            "button", name="Delete"
        ).click()

    def validate_duplicate_player_details_error_message(self) -> None:
        expect(
            self.page.get_by_text("A player with this exact name already exists.")
        ).to_be_visible()