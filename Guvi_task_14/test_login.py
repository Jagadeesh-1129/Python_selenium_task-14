import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


BASE_URL = "https://your-zen-portal-url.com"   # update this
VALID_USER = "jagadeeshrajan2002@gmail.com"
VALID_PASS = "Jiyahiya@24"


@pytest.mark.smoke
def test_successful_login(driver):
    login = LoginPage(driver).open(BASE_URL)
    login.enter_username(VALID_USER).enter_password(VALID_PASS).click_submit()
    dashboard = DashboardPage(driver)
    assert dashboard.is_dashboard_visible()
    dashboard.logout()


@pytest.mark.negative
def test_unsuccessful_login(driver):
    login = LoginPage(driver).open(BASE_URL)
    login.enter_username("wronguser").enter_password("wrongpass").click_submit()
    assert login.is_error_visible()


def test_validate_input_boxes(driver):
    login = LoginPage(driver).open(BASE_URL)
    assert login.find(*LoginPage.USERNAME)
    assert login.find(*LoginPage.PASSWORD)


def test_validate_submit_button(driver):
    login = LoginPage(driver).open(BASE_URL)
    assert login.find(*LoginPage.SUBMIT).is_enabled()


def test_validate_logout_button(driver):
    login = LoginPage(driver).open(BASE_URL)
    login.enter_username(VALID_USER).enter_password(VALID_PASS).click_submit()
    dashboard = DashboardPage(driver)
    assert dashboard.find(*DashboardPage.LOGOUT)
