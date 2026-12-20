from playwright.sync_api import Page


class SauceDemoCheckoutOverviewPage:

    def __init__(self, page: Page):

        self.page = page

        # Título da página
        self.page_title = self.page.locator(
            '[data-test="title"]'
        )

        # Produtos do resumo
        self.product_names = self.page.locator(
            '[data-test="inventory-item-name"]'
        )

        self.product_prices = self.page.locator(
            '[data-test="inventory-item-price"]'
        )

        # Informações de pagamento e entrega
        self.payment_info = self.page.locator(
            '[data-test="payment-info-value"]'
        )

        self.shipping_info = self.page.locator(
            '[data-test="shipping-info-value"]'
        )

        # Resumo financeiro
        self.subtotal = self.page.locator(
            '[data-test="subtotal-label"]'
        )

        self.tax = self.page.locator(
            '[data-test="tax-label"]'
        )

        self.total = self.page.locator(
            '[data-test="total-label"]'
        )

        # Botões
        self.finish_button = self.page.locator(
            '[data-test="finish"]'
        )

        self.cancel_button = self.page.locator(
            '[data-test="cancel"]'
        )

    # Método para obter os nomes dos produtos
    def get_product_names(self) -> list[str]:

        return self.product_names.all_inner_texts()


    # Método para obter os preços dos produtos
    def get_product_prices(self) -> list[str]:

        return self.product_prices.all_inner_texts()


    # Método para obter o subtotal
    def get_subtotal(self) -> str:

        return self.subtotal.inner_text()


    # Método para obter o imposto
    def get_tax(self) -> str:

        return self.tax.inner_text()


    # Método para obter o total
    def get_total(self) -> str:

        return self.total.inner_text()

    # Método para finalizar a compra
    def finish_checkout(self) -> None:

        self.finish_button.click()
      
     # Método para cancelar a ação
    def cancel_checkout(self) -> None:

        self.cancel_button.click()