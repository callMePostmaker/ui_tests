from playwright.sync_api import sync_playwright, expect
from playwright.sync_api import Page


def test_click_and_download(page: Page):
    page.goto('https://demoqa.com/date-picker')

    date_input = page.locator('#datePickerMonthYearInput')
    date_input.click()

    page.locator('.react-datepicker__month-select').select_option('7')
    page.locator('.react-datepicker__year-select').select_option('2023')

    page.locator('.react-datepicker__day--004[aria-label="Choose Friday, August 4th, 2023"]').click()

    assert date_input.input_value() == '08/04/2023'


    date_time_input = page.locator('#dateAndTimePickerInput')
    date_time_input.click()

    page.locator('.react-datepicker__month-read-view--down-arrow').click()
    page.locator('.react-datepicker__month-option >> text=August').click()

    page.locator('.react-datepicker__year-read-view--down-arrow').click()
    page.locator('.react-datepicker__year-option >> text=2030').click()

    page.locator('.react-datepicker__day.react-datepicker__day--030[aria-label="Choose Friday, August 30th, 2030"]').click()

    page.locator('.react-datepicker__time-list-item >> text=12:45').click()

    value = date_time_input.input_value()
    assert value == 'August 30, 2030 12:45 PM'

