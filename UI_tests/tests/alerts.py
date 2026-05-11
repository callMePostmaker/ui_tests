from playwright.sync_api import sync_playwright, expect
from playwright.sync_api import Page


def test_dynamic_elements(page: Page):
    page.goto('https://demoqa.com/alerts')
    DEFAULT_TIMEOUT = 6000

    def handle_allert(dialog):
        assert dialog.message == 'You clicked a button'
        dialog.accept()

    def handle_delayed_alert(dialog):
        assert dialog.message == 'This alert appeared after 5 seconds'
        dialog.accept()

    def handle_confirm_alert(dialog):
        assert dialog.message == 'Do you confirm action?'
        assert dialog.dismiss()
        dialog.accept()

    def handle_prompt(dialog):
        assert dialog.message == 'Please enter your name'
        dialog.accept('Pavel')

    page.once('dialog', handle_allert)
    page.locator('#alertButton').click()


    page.once('dialog', handle_delayed_alert)
    page.locator('#timerAlertButton').click()
    page.wait_for_timeout(DEFAULT_TIMEOUT)

    page.once('dialog', handle_confirm_alert)
    page.locator('#confirmButton').click()
    result_confirm_text = page.locator('#confirmResult').text_content()
    assert 'You selected Cancel' in result_confirm_text

    page.once('dialog', handle_prompt)
    page.locator('#promtButton').click()
    result_prompt_text = page.locator('#promptResult').text_content()
    assert 'Pavel' in result_prompt_text








