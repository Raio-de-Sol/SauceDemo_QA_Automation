from playwright.sync_api import Page


class SauceDemoCheckoutCompletePage:

    def __init__(self, page: Page):

        self.page = page

        # Título da página
        self.page_title = self.page.locator(
            '[data-test="title"]'
        )

        # Mensagem de confirmação
        self.complete_header = self.page.locator(
            '[data-test="complete-header"]'
        )

        # Texto de confirmação da entrega
        self.complete_text = self.page.locator(
            '[data-test="complete-text"]'
        )

        # Botão para retornar à loja
        self.back_home_button = self.page.locator(
            '[data-test="back-to-products"]'
        )

    # Método para retornar à página de produtos
    def go_back_home(self) -> None:
        self.back_home_button.click()