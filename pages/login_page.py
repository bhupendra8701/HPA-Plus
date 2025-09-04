from playwright.sync_api import Page
from utils.config import URL, USER, PASS

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.email_input = page.locator("#input-username")
        self.password_input = page.locator("#password-input")
        self.submit_button = page.locator(
            "body > div.auth-page > div > div > div.col-xxl-3.col-lg-4.col-md-5 > div > div > div > div.auth-content.my-auto > form > div:nth-child(4) > button"
        )

    def goto(self):
    
        self.page.goto(URL)

    def login(self, email: str = USER, password: str = PASS):
       
        self.email_input.wait_for(state="visible", timeout=5000)
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.submit_button.click()
