import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

def test_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()

        # Login
        login_page = LoginPage(page)
        login_page.goto()
        login_page.login()

        # Add button click
        dashboard = DashboardPage(page)
        dashboard.wait_until_loaded()
        dashboard.click_add()          

        page.wait_for_timeout(3000)
        browser.close()

if __name__ == "__main__":
    print("started")
    test_login()
    print("End")