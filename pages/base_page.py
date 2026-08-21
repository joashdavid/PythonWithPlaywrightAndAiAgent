import re

from playwright.sync_api import Page, expect


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def expect_route(self, route: str) -> None:
        expect(self.page).to_have_url(re.compile(rf"/#{re.escape(route)}$"))

    def navigate(self, label: str) -> None:
        self.page.get_by_text(label, exact=True).first.click()