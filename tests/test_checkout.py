import pytest
from playwright.sync_api import Page, expect
from pages.saucedemo_login_page import SauceDemoLoginPage
from pages.saucedemo_inventory_page import SauceDemoInventoryPage
from pages.saucedemo_cart_page import SauceDemoCartPage
from pages.saucedemo_checkout_overview_page import SauceDemoCheckoutOverviewPage
from pages.saucedemo_checkout_info_page import SauceDemoCheckoutInfoPage
from pages.saucedemo_checkout_complete_page import SauceDemoCheckoutCompletePage

# Teste positivo - Caminho feliz

@pytest.mark.usefixtures("configuracao_teste")
def test_preencher_dados_checkout(page: Page):

    product_name = "Sauce Labs Backpack"

    # 1. Criar objeto da página de login
    login_page = SauceDemoLoginPage(page)
      
    # 2. Abrir o site e realizar login
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")
               
    # 3. Criar objeto da página de produtos
    inventory_page = SauceDemoInventoryPage(page)
           
    # 4. Aguardar a lista de produtos
    expect(inventory_page.inventory_list).to_be_visible()

    # 5. Adicionar produto ao carrinho
    inventory_page.add_product_to_cart(product_name)
    
    # 6. Abrir o carrinho  e clicar em checkout
    inventory_page.open_cart()

    # 7. Instanciar SauceDemoCartPage
    cart_page = SauceDemoCartPage(page)
       
   # 8. Aguardar o botão Checkout
    expect(cart_page.checkout_button).to_be_visible()

    # 9. Clicar em Checkout
    cart_page.go_to_checkout()

    # 10. Criar objeto da página de informações
    checkout_page = SauceDemoCheckoutInfoPage(page)

    # 11. Verificar se o formulário está disponível
    expect(checkout_page.first_name_input).to_be_visible()

 # 12. Preencher os dados do comprador se deixo o primeiro campo vazio por exemplo recebo retorno negativo
    checkout_page.fill_checkout_information(
    #   first_name="John",
        first_name="John",
        last_name="Doe",
        postal_code="12345"
    )

    # 13. Validar os dados preenchidos
    expect(checkout_page.first_name_input).to_have_value("John")
    expect(checkout_page.last_name_input).to_have_value("Doe")
    expect(checkout_page.postal_code_input).to_have_value("12345")

    # 14. Avançar no checkout
    checkout_page.continue_checkout()

    # 15. Validar a navegação para o resumo da compra
    expect(page).to_have_url(
        "https://www.saucedemo.com/checkout-step-two.html"
    )

# Teste negativo1 - dados sem preenchimento

# Utilizando Parâmetros para a realização destes negativos

@pytest.mark.parametrize(
    "first_name, last_name, postal_code, mensagem_esperada",
    [
        pytest.param(
            "", "Doe", "12345",
            "First Name is required",
            id="first-name-vazio"
        ),
        pytest.param(
            "John", "", "12345",
            "Last Name is required",
            id="last-name-vazio"
        ),
        pytest.param(
            "John", "Doe", "",
            "Postal Code is required",
            id="postal-code-vazio"
        )
    ]
)

@pytest.mark.usefixtures("configuracao_teste")
def test_checkout_campos_obrigatorios(
    page: Page,
    first_name,
    last_name,
    postal_code,
    mensagem_esperada
):
    # 1. Criar objeto da página de login
    login_page = SauceDemoLoginPage(page)
    
    # 2. Abrir o site e realizar login
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")
    
    # 3. Criar objeto da página de produtos
    inventory_page = SauceDemoInventoryPage(page)
    expect(inventory_page.inventory_list).to_be_visible()
    
    # 4. Adicionar produto ao carrinho
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    inventory_page.open_cart()
    
    # 5. Abrir o checkout
    cart_page = SauceDemoCartPage(page)
    cart_page.go_to_checkout()
    
    # 6. Criar objeto da página de informações
    checkout_page = SauceDemoCheckoutInfoPage(page)

    checkout_page.fill_checkout_information(
    first_name,
    last_name,
    postal_code
)
    checkout_page.continue_checkout()

    expect(checkout_page.error_message).to_be_visible()

    expect(checkout_page.error_message).to_contain_text(
    mensagem_esperada
)

    expect(page).to_have_url(
    "https://www.saucedemo.com/checkout-step-one.html"
)

@pytest.mark.usefixtures("configuracao_teste")
def test_finalizar_compra(page: Page):

    product_name = "Sauce Labs Backpack"
    
    # 1. Criar objeto da página de login
    login_page = SauceDemoLoginPage(page)
          
    # 2. Abrir o site e realizar login
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")
                   
    # 3. Criar objeto da página de produtos
    inventory_page = SauceDemoInventoryPage(page)
    
    # 4. Aguardar a lista de produtos
    expect(inventory_page.inventory_list).to_be_visible()
    
    # 5. Adicionar produto ao carrinho
    inventory_page.add_product_to_cart(product_name)
        
    # 6. Abrir o carrinho  e clicar em checkout
    inventory_page.open_cart()
    
    # 7. Instanciar SauceDemoCartPage
    cart_page = SauceDemoCartPage(page)
           
    # 8. Aguardar o botão Checkout
    expect(cart_page.checkout_button).to_be_visible()
    
    # 9. Clicar em Checkout
    cart_page.go_to_checkout()

    # 10. Criar objeto da página de informações
    checkout_page = SauceDemoCheckoutInfoPage(page)
    
    # 11. Preencher dados do comprador
    checkout_page.fill_checkout_information(
        first_name="John",
        last_name="Doe",
        postal_code="12345"
)
    # 12. avançando no checkout
    checkout_page.continue_checkout()
    
    # indo para o checkout overview
    expect(page).to_have_url(
    "https://www.saucedemo.com/checkout-step-two.html"
)
    # 13. criar objeto da página de overview e verificando o texto da página
    checkout_overview_page = SauceDemoCheckoutOverviewPage(page)
    expect(checkout_overview_page.finish_button).to_be_visible()

     # 14. Clicar no botão finish
    checkout_overview_page.finish_checkout()

    # 15. criar objeto da página final
    checkout_complete_page = SauceDemoCheckoutCompletePage(page)

    expect(checkout_complete_page.page_title).to_have_text(
        "Checkout: Complete!"
    )
    # 16. verificando se url está correta
    expect(page).to_have_url(
    "https://www.saucedemo.com/checkout-complete.html"
)
    
    # 17. verificando se o título da confirmação está correta
    expect(checkout_complete_page.complete_header).to_have_text(
    "Thank you for your order!"
)
    # 18. verificando se a mensagem de pedido concluído está correta
    expect(checkout_complete_page.complete_text).to_contain_text(
    "Your order has been dispatched"
)
    # 19. verificando se o botão back home está visível chamando o método em vez de usar locators
    expect(checkout_complete_page.back_home_button).to_be_visible()

    # 20. clicando no botão back home chamando o método em vez de usar locators
    #checkout_complete_page.back_home_button.click()
    checkout_complete_page.go_back_home()

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

    expect(inventory_page.inventory_list).to_be_visible()

@pytest.mark.usefixtures("configuracao_teste")
def test_cancelar_acao(page: Page):

    product_name = "Sauce Labs Backpack"
    
    # 1. Criar objeto da página de login
    login_page = SauceDemoLoginPage(page)
          
    # 2. Abrir o site e realizar login
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")
                   
    # 3. Criar objeto da página de produtos
    inventory_page = SauceDemoInventoryPage(page)
    
    # 4. Aguardar a lista de produtos
    expect(inventory_page.inventory_list).to_be_visible()
    
    # 5. Adicionar produto ao carrinho
    inventory_page.add_product_to_cart(product_name)
        
    # 6. Abrir o carrinho  e clicar em checkout
    inventory_page.open_cart()
    
    # 7. Instanciar SauceDemoCartPage
    cart_page = SauceDemoCartPage(page)

    # 8. Aguardar o botão Checkout
    expect(cart_page.checkout_button).to_be_visible()
        
    # 9. Clicar em Checkout
    cart_page.go_to_checkout()

    # 10. Criar objeto da página de informações
    checkout_page = SauceDemoCheckoutInfoPage(page)

    # 11. Aguardar o botão Cancel
    expect(checkout_page.cancel_button).to_be_visible()
    
    # 12. Clicar em cancel e retorna para pagina anterior
      
    checkout_page.cancel_checkout()

    expect(page).to_have_url("https://www.saucedemo.com/cart.html")

def test_cancel_overview(page: Page):
    product_name = "Sauce Labs Backpack"
        
    # 1. Criar objeto da página de login
    login_page = SauceDemoLoginPage(page)
              
    # 2. Abrir o site e realizar login
    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")
                       
    # 3. Criar objeto da página de produtos
    inventory_page = SauceDemoInventoryPage(page)
        
    # 4. Aguardar a lista de produtos
    expect(inventory_page.inventory_list).to_be_visible()
        
    # 5. Adicionar produto ao carrinho
    inventory_page.add_product_to_cart(product_name)
            
    # 6. Abrir o carrinho  e clicar em checkout
    inventory_page.open_cart()
        
    # 7. Instanciar SauceDemoCartPage
    cart_page = SauceDemoCartPage(page)
               
    # 8. Aguardar o botão Checkout
    expect(cart_page.checkout_button).to_be_visible()
        
    # 9. Clicar em Checkout
    cart_page.go_to_checkout()
    
    # 10. Criar objeto da página de informações
    checkout_page = SauceDemoCheckoutInfoPage(page)
        
    # 11. Preencher dados do comprador
    checkout_page.fill_checkout_information(
        first_name="John",
        last_name="Doe",
        postal_code="12345"
    )
    # 12. avançando no checkout
    checkout_page.continue_checkout()
        
    # indo para o checkout overview
    expect(page).to_have_url(
        "https://www.saucedemo.com/checkout-step-two.html"
    )
    # 13. criar objeto da página de overview e verificando o texto da página
    checkout_overview_page = SauceDemoCheckoutOverviewPage(page)  

    # 11. Aguardar o botão Cancel
    expect(checkout_overview_page.cancel_button).to_be_visible()
        
    # 12. Clicar em cancel e retorna para pagina anterior
          
    checkout_overview_page.cancel_checkout()
    
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")  