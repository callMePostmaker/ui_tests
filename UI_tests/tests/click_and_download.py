from playwright.sync_api import sync_playwright, expect
from playwright.sync_api import Page


def test_click_and_download(page: Page):
    page.goto('https://demoqa.com/buttons')


    double_click_button = page.locator('#doubleClickBtn')
    right_click_button = page.locator('#rightClickBtn')
    usual_click_button = page.get_by_text('Click Me', exact=True)

    double_click_button.dblclick()
    right_click_button.click(button='right')
    usual_click_button.click()

    expect(page.locator('#doubleClickMessage')).to_have_text('You have done a double click')
    expect(page.locator('#rightClickMessage')).to_have_text('You have done a right click')
    expect(page.locator('#dynamicClickMessage')).to_have_text('You have done a dynamic click')


def test_download_file(page: Page, tmp_path):
    page.goto('https://demoqa.com/upload-download')

    file_path = tmp_path / 'demoqa_test_file.txt'
    file_path.write_text('hello this is a test file for DemoQA upload!')

    page.set_input_files('#uploadFile', str(file_path))

    uploaded_file_name = page.locator('#uploadedFilePath')
    assert file_path.name in uploaded_file_name.inner_text()