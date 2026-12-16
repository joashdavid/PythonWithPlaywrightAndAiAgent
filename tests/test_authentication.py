import re

from playwright.sync_api import Page, expect

from pages.home_page import HomePage
from pages.login_page import LoginPage
import pytest

@pytest.mark.ui
def test_empty_login_is_rejected(page: Page) -> None:
    page.goto("https://snooker-management-sooty.vercel.app/#home")
    login = LoginPage(page)
    login.open_from_home()
    login.submit()

    login.expect_login_error("Please enter email and password")

@pytest.mark.ui
def test_invalid_login_is_rejected(page: Page) -> None:
    page.goto("https://snooker-management-sooty.vercel.app/#home")
    login = LoginPage(page)
    login.open_from_home()
    page.get_by_role("textbox", name="Admin Email").fill("invalid-test-user@example.invalid")
    page.get_by_role("textbox", name="Password").fill("invalid-password-for-audit")
    login.submit()

    login.expect_login_error("Invalid login credentials")
    expect(page.get_by_role("button", name="Logout")).not_to_be_visible()

@pytest.mark.ui
def test_logout_returns_to_public_home(authenticated_page: Page) -> None:
    HomePage(authenticated_page).logout()

    expect(authenticated_page).to_have_url(re.compile(r"/#home$"))
    expect(authenticated_page.get_by_role("button", name="Login")).to_be_visible()
    expect(authenticated_page.get_by_text("Statistics Locked", exact=True)).to_be_visible()