import pytest

from playwright.sync_api import Page, expect
from database.repositories.teams_repository import TeamsRepository
from database.repositories.players_repository import PlayersRepository
from pages.teams_page import TeamsPage


@pytest.fixture
def isolated_teams():
    TeamsRepository.delete_all()
    yield
    TeamsRepository.delete_all()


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

def test_manual_team_creation(authenticated_page: Page, isolated_teams) -> None:
    # Reload data cached during login after the database fixture clears teams.
    authenticated_page.reload()
    teams = TeamsPage(authenticated_page)
    teams.open()
    teams.select_player_for_team("Joash B", "Vikash Denzil")

    player_1 = PlayersRepository.get_by_first_name("Joash")
    player_2 = PlayersRepository.get_by_first_name("Vikash")
    assert player_1 is not None
    assert player_2 is not None

    created_teams = TeamsRepository.get_by_players(player_1["id"], player_2["id"])
    assert len(created_teams) == 1

    teams.clear_all_teams()
    assert TeamsRepository.get_by_players(player_1["id"], player_2["id"]) == []
