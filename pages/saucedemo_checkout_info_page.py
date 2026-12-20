from playwright.sync_api import Page


class SauceDemoCheckoutInfoPage:

    def __init__(self, page: Page):

        self.page = page

        # Campos de identificação do comprador
        self.first_name_input = self.page.locator(
            '[data-test="firstName"]'
        )

        self.last_name_input = self.page.locator(
            '[data-test="lastName"]'
        )

        self.postal_code_input = self.page.locator(
            '[data-test="postalCode"]'
        )

        # Botões e mensagem de erro
        self.continue_button = self.page.locator(
            '[data-test="continue"]'
        )

        self.error_message = self.page.locator(
            '[data-test="error"]'
        )

        self.cancel_button = self.page.locator(
            '[data-test="cancel"]'
        )

    # Método para preencher os dados do checkout
    def fill_checkout_information(
        self,
        first_name: str,
        last_name: str,
        postal_code: str
    ) -> None:

        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)

    # Método para avançar no checkout
    def continue_checkout(self) -> None:

        self.continue_button.click()

    # Método para cancelar a ação
    def cancel_checkout(self) -> None:

        self.cancel_button.click()

