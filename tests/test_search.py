from playwright.sync_api import sync_playwright
from playwright.sync_api import Page

with sync_playwright() as p:
    browser = p.chromium.launch()
    context = browser.new_context()
    page = context.new_page()

def test_basic_duckduckgo_search(page: Page) -> None:
    # Given the DuckDuckGo home page is displayed
    # When the user searches for a phrase
    # Then the search result query is the phrase
    # And the search result links pertain to the phrase
    # And the search result title contains the phrase
    page.goto('https://www.duckduckgo.com', wait_until='networkidle')
    page.locator('#searchbox_input').fill('panda')
    # click button with class 'search__button'
    page.locator('.searchbox_searchButton__LxebD').click()
    page.wait_for_load_state('networkidle')
