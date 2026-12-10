from playwright.sync_api import Page


def click_element(page: Page, selector: str) -> None:
    page.locator(selector).click()
