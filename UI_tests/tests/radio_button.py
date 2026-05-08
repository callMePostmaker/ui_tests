from playwright.sync_api import sync_playwright, expect
from playwright.sync_api import Page

def test_radio_button(page: Page):
        page.goto('https://demoqa.com/radio-button')

        yes_button = page.locator('#yesRadio')
        impressive_button = page.locator('#impressiveRadio')
        no_button = page.locator('#noRadio')

        expect(yes_button).to_be_visible()
        expect(impressive_button).to_be_visible()
        expect(no_button).to_be_visible()

        yes_button.click()
        expect(yes_button).to_be_checked()
        expect(page.locator('.text-success')).to_have_text('Yes')

        impressive_button.click()
        expect(impressive_button).to_be_checked()
        expect(page.locator('.text-success')).to_have_text('Impressive')

        expect(no_button).to_be_disabled()