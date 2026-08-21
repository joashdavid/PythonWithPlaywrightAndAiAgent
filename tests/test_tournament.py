from playwright.sync_api import Page, expect

from pages.teams_page import TeamsPage
from pages.tournament_page import TournamentPage


def test_tournament_page_displays_current_state(authenticated_page: Page) -> None:
    TournamentPage(authenticated_page).open()
    TournamentPage(authenticated_page).expect_current_state()


def test_start_tournament_requires_format_selection(authenticated_page: Page) -> None:
    teams = TeamsPage(authenticated_page)
    teams.open()
    teams.open_start_tournament()

    expect(authenticated_page.get_by_role("heading", name="Start Tournament")).to_be_visible()
    expect(authenticated_page.get_by_text("Singles", exact=True)).to_be_visible()
    expect(authenticated_page.get_by_text("Teams / Doubles", exact=True)).to_be_visible()