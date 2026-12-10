import json

from playwright.sync_api import Page, Route, expect


def test_mocked_event_displays_mocked_availability(page: Page) -> None:
    def handle_route(route: Route) -> None:
        route.fulfill(
            status=200,
            content_type="application/json",
            body=json.dumps(
                {
                    "id": "event-1",
                    "status": "available",
                    "availableTickets": 10,
                }
            ),
        )

    page.route("**/api/events/event-1*", handle_route)

    page.goto("http://localhost:5173/login")
    page.locator("#email").fill("admin@example.com")
    page.locator("#password").fill("password123")
    page.locator(".login-button").click()
    expect(page).to_have_url("http://localhost:5173/events")

    page.goto("http://localhost:5173/events/event-1")

    expect(page.get_by_text("10 tickets available")).to_be_visible()
