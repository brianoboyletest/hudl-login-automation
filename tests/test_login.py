import os
from pages.login_page import LoginPage
from pages.home_page import HomePage


def test_user_can_log_in_with_valid_credentials(driver):
    email = os.getenv("HUDL_EMAIL")
    password = os.getenv("HUDL_PASSWORD")

    assert email, "HUDL_EMAIL is not set"
    assert password, "HUDL_PASSWORD is not set"

    login_page = LoginPage(driver)
    home_page = HomePage(driver)

    login_page.load()
    login_page.login(email, password)

    assert home_page.is_loaded()


def test_user_cannot_log_in_with_invalid_password(driver):
    email = os.getenv("HUDL_EMAIL")

    assert email, "HUDL_EMAIL is not set"

    login_page = LoginPage(driver)

    login_page.load()
    login_page.login(email, "WrongPassword123!")

    assert login_page.is_login_error_displayed()


def test_user_cannot_continue_with_empty_email(driver):
    login_page = LoginPage(driver)

    login_page.load()
    login_page.click_continue()

    assert login_page.is_email_error_displayed()


def test_user_cannot_log_in_with_empty_password(driver):
    email = os.getenv("HUDL_EMAIL")

    assert email, "HUDL_EMAIL is not set"

    login_page = LoginPage(driver)

    login_page.load()
    login_page.enter_email(email)
    login_page.click_continue()
    login_page.click_continue()

    assert login_page.is_password_error_displayed()
