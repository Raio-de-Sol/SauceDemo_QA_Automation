from playwright.sync_api import Page


class SauceDemoCartPage:

    def __init__(self, page: Page):

        self.page = page

        # Localizadores do carrinho
        self.cart_items = self.page.locator(
            '[data-test="inventory-item"]'
        )

        self.product_names = self.page.locator(
            '[data-test="inventory-item-name"]'
        )
        # localizador do botão checkout
        self.checkout_button = self.page.locator(
            '[data-test="checkout"]'
        )

    # método get_cart_product_names para obter lista de produtos no carrinho
    def get_cart_product_names(self) -> list[str]:
        
        return self.product_names.all_inner_texts()

    # método clica no botão checkout
    def go_to_checkout(self) -> None:

        self.checkout_button.click()

    # Método para remover um produto específico do carrinho
    def remove_product_from_cart(self, product_name: str) -> None:

    # Localizar o cartão que contém o produto escolhido    
        product_card = self.cart_items.filter(
        has_text=product_name
    )
    # Localizar o botão Remove dentro desse cartão
        remove_button = product_card.get_by_role(
        "button",
        name="Remove",
        exact=True
    )
    # Clicar no botão correspondente    
        remove_button.click()