import re

from playwright.sync_api import Page, expect

from helpers.common import click_element


def test_complete_event_flow_works(page: Page) -> None:
    page.goto("http://localhost:5173/login")
    page.locator("#email").fill("admin@example.com")
    page.locator("#password").fill("password123")
    page.locator(".login-button").click()

    expect(page).to_have_url("http://localhost:5173/events")

    page.get_by_label("Search events").fill("Playwright")
    expect(page.get_by_text("Advanced Playwright Workshop")).to_be_visible()
    expect(page.get_by_text("React Testing Conference")).to_have_count(0)

    page.get_by_label("Search events").fill("")
    page.locator(".event-card").nth(0).get_by_role("link", name="View details").click()

    page.get_by_label("Number of tickets").fill("2")
    page.get_by_test_id("add-to-cart-main").click()

    expect(page).to_have_url("http://localhost:5173/checkout")
    expect(page.locator(".cart-item")).to_contain_text("Advanced Playwright Workshop")

    page.get_by_label("Full name").fill("Jane Doe")
    page.get_by_label("Email").fill("jane@example.com")
    page.locator("input").nth(2).fill("555-0100")

    page.locator(".confirm-button").click()
    page.wait_for_timeout(1000)

    assert page.locator(".confirmation-message").is_visible() is True
    expect(page.get_by_text(re.compile("Booking confirmed", re.IGNORECASE))).to_be_visible()


def test_booking_confirmation_displays_the_total(page: Page) -> None:
    page.goto("http://localhost:5173/login")
    page.locator("#email").fill("admin@example.com")
    page.locator("#password").fill("password123")
    click_element(page, ".login-button")

    page.locator(".event-card").nth(0).get_by_role("link", name="View details").click()
    page.get_by_label("Number of tickets").fill("2")
    click_element(page, ".add-to-cart-button")

    page.get_by_label("Full name").fill("Jane Doe")
    page.get_by_label("Email").fill("jane@example.com")
    page.get_by_label("Phone").fill("555-0100")

    page.locator(".confirm-button").click(force=True)

    expect(page.get_by_role("heading", name="Booking confirmed")).to_be_visible()
    assert page.locator(".total").text_content() == "Total: $200"
