import re

import pytest
from playwright.sync_api import Page, expect
import subprocess
from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils.config import BASE_URL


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