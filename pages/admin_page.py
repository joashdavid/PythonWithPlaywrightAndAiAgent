from playwright.sync_api import Page, expect

from .base_page import BasePage


class AdminPage(BasePage):
    def open(self) -> None:
        self.navigate("Admin")
        self.expect_route("admin")

    def expect_management_areas(self) -> None:
        expect(self.page.get_by_role("heading", name="Admin Dashboard")).to_be_visible()
        expect(self.page.get_by_role("heading", name="Manage Players")).to_be_visible()
        expect(self.page.get_by_role("heading", name="Manage Teams")).to_be_visible()
        expect(self.page.get_by_role("heading", name="Manage Tournaments")).to_be_visible()
        expect(self.page.get_by_role("heading", name="View History")).to_be_visible()