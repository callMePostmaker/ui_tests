from playwright.sync_api import sync_playwright, expect
from playwright.sync_api import Page

def test_radio_button(page: Page):
        page.goto('https://demoqa.com/radio-button')

        yes_button = page.locator('#yesRadio')
        expect(yes_button).to_be_checked()
        expect(page.locator('.text-success')).to_have_text('yes')