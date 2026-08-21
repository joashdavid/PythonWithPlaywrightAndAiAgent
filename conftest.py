import re

import pytest
from playwright.sync_api import Page, expect

from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils.config import BASE_URL


@pytest.fixture
def authenticated_page(page: Page) -> Page:
    page.goto(BASE_URL)
    login = LoginPage(page)
    login.open_from_home()
    login.login()
    login.expect_authenticated()
    return page


@pytest.fixture
def public_home(page: Page) -> Page:
    page.goto(BASE_URL)
    expect(page).to_have_url(re.compile(r"/#home$"))
    return page