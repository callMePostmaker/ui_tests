from playwright.sync_api import sync_playwright, expect
from playwright.sync_api import Page


def test_dynamic_elements(page: Page):
    page.goto('https://demoqa.com/dynamic-properties')
    DEFAULT_TIMEOUT = 6000

    dynamic_button = page.locator('#visibleAfter')
    expect(dynamic_button).to_be_visible(timeout=DEFAULT_TIMEOUT)
    dynamic_button.click()

    enable_button = page.locator('#enableAfter')
    expect(enable_button).to_be_enabled(timeout=DEFAULT_TIMEOUT)
    enable_button.click()




