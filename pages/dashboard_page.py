from playwright.sync_api import Page

class DashboardPage:
    def __init__(self, page: Page):
        self.page = page
        # Your provided selector:
        self.add_button = page.locator(
            "#calendar > div.fc-header-toolbar.fc-toolbar.fc-toolbar-ltr > div:nth-child(1) > button.fc-addButton-button.fc-button.fc-button-primary"
        )

    def wait_until_loaded(self):
        # Wait for the calendar (or any stable element) so we know the page is ready
        self.page.wait_for_selector("#calendar", state="visible", timeout=10000)

    def click_add(self):
        self.add_button.wait_for(state="visible", timeout=10000)
        self.add_button.click()
