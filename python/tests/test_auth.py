from playwright.sync_api import Page, expect


def test_user_can_log_in(page: Page) -> None:
    page.goto("/login")

    page.locator("#email").fill("admin@example.com")
    page.locator("#password").fill("password123")
    page.locator(".login-button").click()

    expect(page).to_have_url("/events")
    expect(page.get_by_role("heading", name="Events")).to_be_visible()
