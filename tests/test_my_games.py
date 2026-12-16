from playwright.sync_api import Page, expect

from pages.my_games_page import MyGamesPage
import pytest

@pytest.mark.ui
def test_my_games_displays_empty_statistics(authenticated_page: Page) -> None:
    MyGamesPage(authenticated_page).open()
    MyGamesPage(authenticated_page).expect_empty_state()

@pytest.mark.ui
def test_record_game_requires_opponent_name(authenticated_page: Page) -> None:
    games = MyGamesPage(authenticated_page)
    games.open()
    games.record_game()
    games.save_game()

    expect(authenticated_page.get_by_text("Opponent name required", exact=True)).to_be_visible()