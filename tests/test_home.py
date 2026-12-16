from playwright.sync_api import Page

from pages.home_page import HomePage
import pytest


@pytest.mark.ui
def test_authenticated_home_displays_dashboard(authenticated_page: Page) -> None:
    HomePage(authenticated_page).expect_authenticated()