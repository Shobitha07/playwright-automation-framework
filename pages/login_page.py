from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = "#user-name"
    PASSWORD = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR = '[data-test="error"]'

    def load(self):
        self.open("/")
        return self

    def login(self, username: str, password: str):
        self.page.fill(self.USERNAME, username)
        self.page.fill(self.PASSWORD, password)
        self.page.click(self.LOGIN_BUTTON)

    def error_message(self) -> str:
        return self.page.locator(self.ERROR).inner_text()
