import re

import pytest
from playwright.sync_api import Page, expect

from pages.base_page import BasePage
from utils.config import BASE_URL


@pytest.mark.parametrize(
    ("label", "route"),
    [
        ("Home", "home"),
        ("Players", "players"),
        ("Teams", "teams"),
        ("Tournament", "tournament"),
        ("History", "history"),
        ("Rules", "rules"),
        ("My Games", "my-games"),
        ("Admin", "admin"),
    ],
)
def test_authenticated_navigation_reaches_route(
    authenticated_page: Page, label: str, route: str
) -> None:
    navigation = BasePage(authenticated_page)
    navigation.navigate(label)
    navigation.expect_route(route)


@pytest.mark.parametrize("route", ["players", "teams", "tournament", "my-games", "admin"])
def test_protected_route_redirects_logged_out_user(page: Page, route: str) -> None:
    page.goto(f"{BASE_URL.rsplit('#', 1)[0]}#{route}")

    expect(page).to_have_url(re.compile(r"/#(?:home|login)$"))
    protected_content = page.get_by_text("Statistics Locked", exact=True).or_(
        page.get_by_role("heading", name="Manager Login")
    )
    expect(protected_content).to_be_visible()