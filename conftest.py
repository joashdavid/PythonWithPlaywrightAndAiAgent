
import os
import re
import shutil
import subprocess

import pytest
from collections.abc import Generator
from playwright.sync_api import (
    APIRequestContext,
    Page,
    Playwright,
    expect,
)

from dotenv import load_dotenv

from pages.login_page import LoginPage
from utils.config import BASE_URL


# Load local .env variables.
# GitHub Actions environment variables will remain available.
load_dotenv()


# ============================================================
# CONFIGURATION HELPERS
# ============================================================

def get_required_env(*names: str) -> dict[str, str]:
    """Read required environment variables and report missing names."""
    values = {name: os.getenv(name) for name in names}

    missing = [name for name, value in values.items() if not value]

    if missing:
        pytest.fail(
            f"Missing required environment variables: {', '.join(missing)}"
        )

    return values


def get_base_url() -> str:
    """Get the application URL."""
    base_url = os.getenv("BASE_URL") or BASE_URL

    if not base_url:
        pytest.fail("BASE_URL is not configured")

    return base_url.rstrip("/")


# ============================================================
# VERCEL AUTOMATION BYPASS
# ============================================================

@pytest.fixture
def browser_context_args(browser_context_args):
    """
    Add Vercel deployment protection bypass headers
    to Playwright browser contexts.
    """

    bypass_secret = os.getenv("VERCEL_AUTOMATION_BYPASS_SECRET")

    headers = dict(
        browser_context_args.get("extra_http_headers", {})
    )

    if bypass_secret:
        headers["x-vercel-protection-bypass"] = bypass_secret
        headers["x-vercel-set-bypass-cookie"] = "true"

    return {
        **browser_context_args,
        "extra_http_headers": headers,
    }


# ============================================================
# UI FIXTURES
# ============================================================

@pytest.fixture
def public_home(page: Page) -> Page:
    """Open the public home page."""

    page.goto(get_base_url())

    expect(page).to_have_url(re.compile(r"/#home$"))

    return page


@pytest.fixture
def authenticated_page(page: Page) -> Page:
    """Login through the UI and return an authenticated page."""

    page.goto(get_base_url())

    login = LoginPage(page)
    login.open_from_home()
    login.login()
    login.expect_authenticated()

    return page


# ============================================================
# API FIXTURES
# ============================================================

@pytest.fixture(scope="session")
def access_token(playwright: Playwright) -> str:
    """
    Authenticate against Supabase using the password grant
    and return the access token.
    """

    config = get_required_env(
        "SUPABASE_URL",
        "SUPABASE_ANON_KEY",
        "TEST_EMAIL",
        "TEST_PASSWORD",
    )

    auth_context = playwright.request.new_context(
        base_url=config["SUPABASE_URL"],
        extra_http_headers={
            "apikey": config["SUPABASE_ANON_KEY"],
            "Content-Type": "application/json",
        },
    )

    try:
        response = auth_context.post(
            "/auth/v1/token?grant_type=password",
            data={
                "email": config["TEST_EMAIL"],
                "password": config["TEST_PASSWORD"],
            },
        )

        if response.status != 200:
            pytest.fail(
                f"Supabase authentication failed. "
                f"HTTP status: {response.status}. "
                f"Response: {response.text()}"
            )

        response_body = response.json()
        token = response_body.get("access_token")

        if not token:
            pytest.fail("Supabase did not return an access token")

        return token

    finally:
        auth_context.dispose()


@pytest.fixture(scope="session")
def api_context(
    playwright: Playwright,
    access_token: str,
) -> Generator[APIRequestContext, None, None]:
    """
    Create an authenticated API request context.
    """

    config = get_required_env(
        "SUPABASE_URL",
        "SUPABASE_ANON_KEY",
    )

    context = playwright.request.new_context(
        base_url=config["SUPABASE_URL"],
        extra_http_headers={
            "apikey": config["SUPABASE_ANON_KEY"],
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json",
        },
    )

    try:
        yield context

    finally:
        context.dispose()


# ============================================================
# DATABASE FIXTURES
# ============================================================

@pytest.fixture
def cleanup_test_players():
    """
    Track test players and delete them after each test.
    """

    created_players = []

    yield created_players

    # Import repository only when database cleanup is needed.
    from database.repositories.players_repository import PlayersRepository

    for player in created_players:
        try:
            PlayersRepository.delete(player["id"])

        except Exception as error:
            print(
                f"Warning: Failed to cleanup player "
                f"{player.get('id')}: {error}"
            )


@pytest.fixture
def create_and_track_player(cleanup_test_players):
    """
    Create a player and automatically track it for cleanup.
    """

    def _create_player(
        first_name: str,
        last_name: str,
        age: int,
    ):

        from database.repositories.players_repository import PlayersRepository

        player_data = {
            "first_name": first_name,
            "last_name": last_name,
            "age": age,
        }

        result = PlayersRepository.create(player_data)

        if result:
            player = result[0] if isinstance(result, list) else result
            cleanup_test_players.append(player)

        return result

    return _create_player


# ============================================================
# ALLURE REPORT
# ============================================================

@pytest.hookimpl(trylast=True)
def pytest_sessionfinish(session, exitstatus):

    print("\n==========================================")
    print("Test execution completed")
    print(f"Exit status: {exitstatus}")

    results_dir = session.config.getoption(
        "allure_report_dir",
        default=None,
    )

    if not results_dir or session.config.option.collectonly:
        return

    allure = shutil.which(
        "allure.cmd" if os.name == "nt" else "allure"
    )

    if not allure:
        print(
            "Allure CLI not found; results saved to:",
            results_dir,
        )
        return

    print(f"Launching Allure report from {results_dir}...")
    print("==========================================")

    subprocess.Popen([
        allure,
        "serve",
        os.path.abspath(results_dir),
    ])
