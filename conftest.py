import re

import pytest
from playwright.sync_api import Page, expect
import subprocess
from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils.config import BASE_URL
from database.repositories.players_repository import PlayersRepository
import os
import shutil


@pytest.fixture
def authenticated_page(page: Page) -> Page:
    page.goto(BASE_URL)
    login = LoginPage(page)
    login.open_from_home()
    login.login()
    login.expect_authenticated()
    return page

# @pytest.fixture(scope="session")
# def browser_type_launch_args():
#     return {"args": ["--start-maximized"]}


# @pytest.fixture(scope="session")
# def browser_context_args():
#     return {"viewport": None}

@pytest.fixture
def public_home(page: Page) -> Page:
    page.goto(BASE_URL)
    expect(page).to_have_url(re.compile(r"/#home$"))
    return page


@pytest.fixture
def cleanup_test_players():
    """Fixture to cleanup test players after each test."""
    created_players = []

    yield created_players

    # Cleanup phase: Delete all created test players
    for player in created_players:
        try:
            PlayersRepository.delete(player["id"])
        except Exception as e:
            print(f"Warning: Failed to cleanup player {player.get('id')}: {str(e)}")


@pytest.fixture
def create_and_track_player(cleanup_test_players):
    """Helper fixture to create a player and automatically track it for cleanup."""
    def _create_player(first_name: str, last_name: str, age: int):
        player_data = {
            "first_name": first_name,
            "last_name": last_name,
            "age": age
        }
        result = PlayersRepository.create(player_data)
        if result:
            cleanup_test_players.append(result[0] if isinstance(result, list) else result)
        return result

    return _create_player


@pytest.hookimpl(trylast=True)
def pytest_sessionfinish(session, exitstatus):
    print("\n==========================================")
    print("Test execution completed")
    print(f"Exit status: {exitstatus}")
    print("Launching Allure report...")
    print("==========================================")

    subprocess.Popen(
        'allure serve "reports/allure-results"',
        shell=True
    )