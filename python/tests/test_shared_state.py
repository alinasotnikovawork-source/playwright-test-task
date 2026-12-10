import pytest
from playwright.sync_api import Browser, Page, expect


@pytest.fixture(scope="class")
def shared_page(browser: Browser):
    page = browser.new_page()

    page.goto("http://localhost:5173/login")
    page.locator("#email").fill("admin@example.com")
    page.locator("#password").fill("password123")
    page.locator(".login-button").click()

    yield page

    page.close()


class TestCartPersistenceAcrossTheBookingFlow:
    def test_add_an_event_to_the_shared_cart(self, shared_page: Page) -> None:
        shared_page.locator(".event-card").nth(1).get_by_role("link", name="View details").click()
        shared_page.get_by_test_id("add-to-cart-main").click()

        expect(shared_page).to_have_url("http://localhost:5173/checkout")
        expect(shared_page.locator(".cart-item")).to_contain_text("React Testing Conference")

    def test_complete_checkout_using_the_existing_shared_cart(self, shared_page: Page) -> None:
        shared_page.goto("http://localhost:5173/checkout")

        expect(shared_page.locator(".cart-item")).to_contain_text("React Testing Conference")

        shared_page.get_by_label("Full name").fill("Sam Lee")
        shared_page.get_by_label("Email").fill("sam@example.com")
        shared_page.get_by_label("Phone").fill("555-0199")
        shared_page.locator(".confirm-button").click()

        expect(shared_page.get_by_role("heading", name="Booking confirmed")).to_be_visible()
