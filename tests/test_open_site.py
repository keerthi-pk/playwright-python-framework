from config.config import BASE_URL
from utils.logger import logger


def test_open_saucedemo(page):
    logger.info("Opening Sauce Demo")

    page.goto(BASE_URL)
    page.wait_for_timeout(2000)  # Wait for the page to load
    assert page.title() == "Swag Labs"

    logger.info("Page opened successfully")