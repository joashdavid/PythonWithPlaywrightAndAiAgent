import re

from playwright.sync_api import Page, expect

from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils.config import BASE_URL
import pytest

@pytest.mark.ui
def test_authenticated_user_sees_dashboard(page: Page) -> None:
    page.goto(BASE_URL)
    login = LoginPage(page)
    login.open_from_home()
    login.login()
    login.expect_authenticated()
    HomePage(page).expect_authenticated()