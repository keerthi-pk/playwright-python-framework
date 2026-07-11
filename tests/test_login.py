from config.config import BASE_URL


def test_login_page(page):
    page.goto(BASE_URL)
    page.wait_for_timeout(2000)  # Wait for the page to load
    assert page.title() == "Swag Labs"
