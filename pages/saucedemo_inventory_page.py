from playwright.sync_api import Page


class SauceDemoInventoryPage:

    def __init__(self, page: Page):

        self.page = page

        # Seletores da página de produtos-Localizam: 1-Lista de inventário, 2-nome item no inventário 3-acesso ao carrinho e 4-contador de produtos no carrinho
        self.inventory_list = self.page.locator(
            '[data-test="inventory-list"]'
        )

        self.product_names = self.page.locator(
            '[data-test="inventory-item-name"]'
        )

        self.shopping_cart_link = self.page.locator(
            '[data-test="shopping-cart-link"]'
        )

        self.shopping_cart_badge = self.page.locator(
           '[data-test="shopping-cart-badge"]'
        )

    #método get_product_names para obter lista de produtos
    def get_product_names(self) -> list[str]:

        return self.product_names.all_inner_texts()
    
    # método que adiciona o produto ao carrinho e Localiza o cartão correspondente ao produto através do filter
    def add_product_to_cart(self, product_name: str) -> None:

    # Localiza o cartão do produto escolhido
        produto = (
            self.page.locator('[data-test="inventory-item"]')
            .filter(has_text=product_name)
    )
    # Localiza o botão dentro do cartão e clica
        produto.get_by_role(
            "button",
            name="Add to cart"
    ).click()
        
    # Abre o carrinho
    def open_cart(self) -> None:

        self.shopping_cart_link.click()