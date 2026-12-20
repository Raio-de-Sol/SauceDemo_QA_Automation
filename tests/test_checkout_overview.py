import pytest
from playwright.sync_api import Page, expect
from decimal import Decimal

from pages.saucedemo_login_page import SauceDemoLoginPage
from pages.saucedemo_inventory_page import SauceDemoInventoryPage
from pages.saucedemo_cart_page import SauceDemoCartPage
from pages.saucedemo_checkout_info_page import SauceDemoCheckoutInfoPage
from pages.saucedemo_checkout_overview_page import SauceDemoCheckoutOverviewPage

# função auxiliar que converte texto em decimal 

def converter_moeda(valor: str) -> Decimal:

    return Decimal(valor.split("$")[-1].strip())

@pytest.mark.usefixtures("configuracao_teste")
def test_validar_resumo_compra(page: Page):

    # 1. Criar objeto da página de login
    login_page = SauceDemoLoginPage(page)
        
    # 2. Abrir o site e realizar login
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")
        
    # 3. Criar objeto da página de produtos
    inventory_page = SauceDemoInventoryPage(page)
    expect(inventory_page.inventory_list).to_be_visible()
        
    # 4. Adicionar o Sauce Labs Backpack
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    
    # 5. Abrir o carrinho
    inventory_page.open_cart()

    # 6. Criar objeto da página do carrinho
    cart_page = SauceDemoCartPage(page)

    # 7. Avançar para Checkout
    cart_page.go_to_checkout()

    # 8. Criar objeto da página de informações
    checkout_info_page = SauceDemoCheckoutInfoPage(page)
    
    # 9. Preencher os dados do comprador
    checkout_info_page.fill_checkout_information(
        "John",
        "Doe",
        "12345"
    )

    # 10. Avançar para Checkout Overview
    checkout_info_page.continue_checkout()

    # 11. Criar objeto da página de resumo
    overview_page = SauceDemoCheckoutOverviewPage(page)
 
    # 12. Verificar se chegou à página de resumo
    expect(page).to_have_url(
            "https://www.saucedemo.com/checkout-step-two.html"
        )

    # 13. verificar a disponibilidade dos campos na aplicação
    expect(overview_page.page_title).to_have_text(
        "Checkout: Overview"
    )
    expect(overview_page.product_names.first).to_be_visible()
    expect(overview_page.product_prices.first).to_be_visible()
    expect(overview_page.subtotal).to_be_visible()
    expect(overview_page.tax).to_be_visible()
    expect(overview_page.total).to_be_visible()

   # 14. Consultar dados aplicação 
    nomes = overview_page.get_product_names()
    precos = overview_page.get_product_prices()

    subtotal_texto = overview_page.get_subtotal()
    imposto_texto = overview_page.get_tax()
    total_texto = overview_page.get_total()

    # 15. Converter os valores monetários
    precos_decimal = [
        converter_moeda(preco) for preco in precos
]

    subtotal_decimal = converter_moeda(subtotal_texto)
    imposto_decimal = converter_moeda(imposto_texto)
    total_decimal = converter_moeda(total_texto)

    # Validar o produto escolhido
    assert nomes == ["Sauce Labs Backpack"]

    # Validar o preço individual
    assert precos_decimal == [Decimal("29.99")]

    # Validar se a soma dos produtos corresponde ao subtotal
    assert sum(precos_decimal, Decimal("0.00")) == subtotal_decimal

    # Validar se subtotal + imposto corresponde ao total
    assert subtotal_decimal + imposto_decimal == total_decimal

    # Validar se o imposto corresponde ao valor calculado na aplicação
    assert imposto_decimal == Decimal("2.40")

@pytest.mark.usefixtures("configuracao_teste")
def test_validar_resumo_compra_dois_produtos(page: Page): 
    # 1. Criar objeto da página de login
    login_page = SauceDemoLoginPage(page)
            
    # 2. Abrir o site e realizar login
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")
            
    # 3. Criar objeto da página de produtos
    inventory_page = SauceDemoInventoryPage(page)
    expect(inventory_page.inventory_list).to_be_visible()

    # 4. Definir os produtos escolhidos
    produtos_escolhidos = [
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light"]

    # 5. Adicionar os dois produtos utilizando FOR
    for produto in produtos_escolhidos:
        inventory_page.add_product_to_cart(produto)
    
    # 6. Verificar o contador do carrinho  
    expect(inventory_page.shopping_cart_badge).to_have_text("2")
      
    # 7. Abrir o carrinho  
    inventory_page.open_cart()
      
    # 8. Criar o objeto da página do carrinho
    cart_page = SauceDemoCartPage(page)  
    
    # 9. Aguardar os produtos aparecerem
    expect(cart_page.product_names.first).to_be_visible()

    # 10. Verificar a quantidade de produtos
    expect(cart_page.product_names).to_have_count(2)
       
    # 11. Obter os nomes dos produtos do carrinho
    nomes_no_carrinho = cart_page.get_cart_product_names()

      
    # 7. Avançar para Checkout
    cart_page.go_to_checkout()
    
    # 8. Criar objeto da página de informações
    checkout_info_page = SauceDemoCheckoutInfoPage(page)
        
    # 9. Preencher os dados do comprador
    checkout_info_page.fill_checkout_information(
         "John",
         "Doe",
         "12345"
    )
    
    # 10. Avançar para Checkout Overview
    checkout_info_page.continue_checkout()

    # 11. Criar objeto da página de resumo
    overview_page = SauceDemoCheckoutOverviewPage(page)
     
       
    # 12. Verificar se os dois produtos escolhidos estão presentes no carrinho
    #expect(page).to_have_url(
    #            "https://www.saucedemo.com/checkout-step-two.html"
    #        )
    
    # 13. verificar a disponibilidade dos campos na aplicação
    expect(overview_page.page_title).to_have_text(
        "Checkout: Overview"
    )
    expect(overview_page.product_names.first).to_be_visible()
    expect(overview_page.product_prices.first).to_be_visible()
    expect(overview_page.subtotal).to_be_visible()
    expect(overview_page.tax).to_be_visible()
    expect(overview_page.total).to_be_visible()

   # 14. Consultar dados aplicação 
    nomes = overview_page.get_product_names()
    precos = overview_page.get_product_prices()

    subtotal_texto = overview_page.get_subtotal()
    imposto_texto = overview_page.get_tax()
    total_texto = overview_page.get_total()

    # 15. Converter os valores monetários
    precos_decimal = [
        converter_moeda(preco) for preco in precos
]

    subtotal_decimal = converter_moeda(subtotal_texto)
    imposto_decimal = converter_moeda(imposto_texto)
    total_decimal = converter_moeda(total_texto)

    # 16. validar se os produtos demonstrados correspondem aos escolhidos
    assert set(nomes) == set(produtos_escolhidos)

    # 17. Validar se os preços apresentados correspondem aos valores esperados
    assert sorted(precos_decimal) == sorted([
    Decimal("29.99"), 
    Decimal("9.99")
])

    assert sum(precos_decimal, Decimal("0.00")) == subtotal_decimal
    assert subtotal_decimal + imposto_decimal == total_decimal

    # Validar se o imposto corresponde ao valor calculado na aplicação
    assert imposto_decimal == Decimal("3.20")