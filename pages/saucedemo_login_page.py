from playwright.sync_api import Page


class SauceDemoLoginPage:

    def __init__(self, page: Page):

        self.page = page

        # Seletores do Login
        self.username_input = self.page.locator("#user-name")
        self.password_input = self.page.locator("#password")
        self.login_button = self.page.locator("#login-button")
        self.error_message = self.page.locator('[data-test="error"]')

    def navigate(self):

        self.page.goto("https://www.saucedemo.com/")

    def login(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    # método para obter o texto com a msg de erro
    def get_error_message(self) -> str:

        return self.error_message.inner_text()
    
    # método para consultar a URL atual
    def get_current_url(self) -> str:

        return self.page.url