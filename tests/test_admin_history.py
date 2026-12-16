from playwright.sync_api import Page, expect

from pages.admin_page import AdminPage
from pages.history_page import HistoryPage
import pytest

@pytest.mark.ui
def test_admin_dashboard_exposes_management_areas(authenticated_page: Page) -> None:
    admin = AdminPage(authenticated_page)
    admin.open()
    admin.expect_management_areas()

@pytest.mark.ui
def test_history_displays_completed_tournament_data(authenticated_page: Page) -> None:
    HistoryPage(authenticated_page).open()
    HistoryPage(authenticated_page).expect_completed_tournament()