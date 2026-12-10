from playwright.sync_api import Page, expect


def test_user_can_view_event_details(page: Page) -> None:
    page.goto("http://localhost:5173/login")
    page.locator("#email").fill("admin@example.com")
    page.locator("#password").fill("password123")
    page.locator(".login-button").click()

    page.locator(".event-card").nth(0).get_by_role("link", name="View details").click()

    expect(page.get_by_role("heading", name="Advanced Playwright Workshop")).to_be_visible()
    expect(page.get_by_text("5 tickets available")).to_be_visible()


def test_user_can_add_an_event_to_the_cart(page: Page) -> None:
    page.goto("http://localhost:5173/login")
    page.locator("#email").fill("admin@example.com")
    page.locator("#password").fill("password123")
    page.locator(".login-button").click()

    page.locator(".event-card").nth(0).get_by_role("link", name="View details").click()
    page.locator(".add-to-cart-button").click()

    expect(page).to_have_url("http://localhost:5173/checkout")
    expect(page.locator(".cart-item")).to_contain_text("Advanced Playwright Workshop")


def test_clicking_add_to_cart_works_from_the_event_page(page: Page) -> None:
    page.goto("http://localhost:5173/login")
    page.locator("#email").fill("admin@example.com")
    page.locator("#password").fill("password123")
    page.locator(".login-button").click()

    page.locator(".event-card").nth(0).get_by_role("link", name="View details").click()

    page.get_by_role("button", name="Add to cart").click()

    expect(page).to_have_url("http://localhost:5173/checkout")
