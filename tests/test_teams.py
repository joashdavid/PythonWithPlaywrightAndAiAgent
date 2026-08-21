from playwright.sync_api import Page, expect

from pages.teams_page import TeamsPage


def test_empty_manual_team_is_rejected(authenticated_page: Page) -> None:
    teams = TeamsPage(authenticated_page)
    teams.open()
    teams.create_team()

    expect(
        authenticated_page.get_by_text("Select two different players", exact=True)
    ).to_be_visible()


def test_team_page_exposes_manual_random_and_singles_flows(
    authenticated_page: Page,
) -> None:
    teams = TeamsPage(authenticated_page)
    teams.open()

    teams.expect_creation_options()
    teams.open_start_tournament()

    expect(authenticated_page.get_by_role("heading", name="Start Tournament")).to_be_visible()
    expect(authenticated_page.get_by_text("Singles", exact=True)).to_be_visible()
    expect(authenticated_page.get_by_text("Teams / Doubles", exact=True)).to_be_visible()