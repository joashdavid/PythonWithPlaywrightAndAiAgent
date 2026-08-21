from playwright.sync_api import Page, expect


def test_playwright_browser_seed(page: Page) -> None:
    page.set_content("<main><h1>Playwright is ready</h1></main>")

    expect(page.get_by_role("heading", name="Playwright is ready")).to_be_visible()