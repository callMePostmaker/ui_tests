from playwright.sync_api import sync_playwright
from playwright.sync_api import Page


def test_checkbox(page: Page):
    page.goto('https://demoqa.com/checkbox')

    for i in range(6):
        closed = page.locator(".rc-tree-switcher.rc-tree-switcher_close")
        if closed.count() > 0:
            closed.first.click()
            page.wait_for_timeout(300)
        else:
            break

    page.locator('span[aria-label="Select Desktop"]').click()
    page.locator('span[aria-label="Select WorkSpace"]').click()
    page.locator('span[aria-label="Select Office"]').click()
    page.locator('span[aria-label="Select Downloads"]').click()

    result = page.locator('#result').inner_text()

    assert 'home' in result, "отсутствует home, выбраны не все ЧБ"
