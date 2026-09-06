import re
import pytest
from playwright.sync_api import APIRequestContext, Page, Playwright, expect
import subprocess
from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils.config import BASE_URL
from database.repositories.players_repository import PlayersRepository
import os
import shutil
from collections.abc import Generator

@pytest.fixture
def authenticated_page(page: Page) -> Page:
    page.goto(BASE_URL)
    login = LoginPage(page)
    login.open_from_home()
    login.login()
    login.expect_authenticated()
    return page

@pytest.fixture(scope="session")
def access_token(playwright: Playwright) -> str:
    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_ANON_KEY")
    email = os.getenv("TEST_EMAIL")
    password = os.getenv("TEST_PASSWORD")

    if not all([supabase_url, supabase_key, email, password]):
        pytest.fail("Required Supabase API environment variables are missing")

    auth_context = playwright.request.new_context(
        base_url=supabase_url,
        extra_http_headers={
            "apikey": supabase_key,
            "Content-Type": "application/json",
        },
    )

    try:
        response = auth_context.post(
            "/auth/v1/token?grant_type=password",
            data={
                "email": email,
                "password": password,
            },
        )

        assert response.status == 200, (
            f"Login failed: {response.status} {response.text()}"
        )

        response_body = response.json()
        token = response_body.get("access_token")

        assert token, "Access token was not returned"
        return token
    finally:
        auth_context.dispose()

@pytest.fixture(scope="session")
def api_context(
    playwright: Playwright,
    access_token: str,
) -> Generator[APIRequestContext, None, None]:
    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_ANON_KEY")
    context = playwright.request.new_context(
        base_url=supabase_url,
        extra_http_headers={
            "apikey": supabase_key,
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json",
        },
    )

    yield context

    context.dispose()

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
    results_dir = session.config.getoption("allure_report_dir", default=None)
    if not results_dir or session.config.option.collectonly:
        return
    allure = shutil.which("allure.cmd" if os.name == "nt" else "allure")
    if not allure:
        print("Allure CLI not found; results saved to:", results_dir)
        return
    print(f"Launching Allure report from {results_dir}...")
    print("==========================================")
    subprocess.Popen([allure, "serve", os.path.abspath(results_dir)])
