import pytest

from playwright.sync_api import Page, expect

from pages.rules_page import RulesPage


def test_rules_page_switches_between_snooker_and_pool(authenticated_page: Page) -> None:
    rules = RulesPage(authenticated_page)
    rules.open()
    rules.expect_rulebook()

    rules.select_pool()
    expect(authenticated_page.get_by_text("Break Shot", exact=False)).to_be_visible()
    expect(authenticated_page.get_by_text("Calling the 8-Ball", exact=False)).to_be_visible()


@pytest.mark.xfail(
    strict=True,
    reason="Rules search accepts input but does not filter unrelated rule sections",
)
def test_rules_search_field_filters_results(authenticated_page: Page) -> None:
    rules = RulesPage(authenticated_page)
    rules.open()
    rules.search("foul")

    search = authenticated_page.get_by_role("textbox", name="Search rules...")
    expect(search).to_have_value("foul")
    expect(authenticated_page.get_by_text("Fouls", exact=False).first).to_be_visible()
    expect(
        authenticated_page.get_by_text("Objective of the Game", exact=False)
    ).not_to_be_visible()