import re

from playwright.sync_api import Page, expect

from utils.config import required_credential

from .base_page import BasePage


class LoginPage(BasePage):
    email_field = "Admin Email"
    password_field = "Password"

    def open_from_home(self) -> None:
        self.page.get_by_role("button", name=re.compile(r"Sign In")).click()
        self.expect_route("login")

    def login(self) -> None:
        self.page.get_by_role("textbox", name=self.email_field).fill(
            required_credential("TEST_EMAIL")
        )
        self.page.get_by_role("textbox", name=self.password_field).fill(
            required_credential("TEST_PASSWORD")
        )
        self.page.get_by_role("main").get_by_role("button", name="Sign In").click()

    def submit(self) -> None:
        self.page.get_by_role("main").get_by_role("button", name="Sign In").click()

    def expect_login_error(self, message: str) -> None:
        expect(self.page.get_by_text(message, exact=True)).to_be_visible()

    def expect_authenticated(self) -> None:
        self.expect_route("home")
        logout = self.page.get_by_role("button", name="Logout")
        account_menu = self.page.get_by_role("navigation").get_by_role("button")
        expect(logout.or_(account_menu)).to_be_visible()