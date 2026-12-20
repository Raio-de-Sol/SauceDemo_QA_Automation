import pytest
from playwright.sync_api import Page, expect

# Importamos as 2 classes criadas na pasta pages
from pages.saucedemo_login_page import SauceDemoLoginPage
from pages.saucedemo_inventory_page import SauceDemoInventoryPage
from pages.saucedemo_cart_page import SauceDemoCartPage

    # 1. NOSSA FIXTURE - Lembrando que cada teste recebe sua própria fixture page

@pytest.fixture
def pagina_login(page: Page):
  
    print("Preparando página de login")
    yield page
    print("Finalizando fixture de login")

@pytest.mark.usefixtures("configuracao_teste")
    
def test_listar_produtos(pagina_login: Page):
    # 1. Instanciando as 2 páginas passando o objeto 'page' para elas

    login_page = SauceDemoLoginPage(pagina_login)

    login_page.navigate()

    login_page.login("standard_user", "secret_sauce")

    #Criar o objeto inventoryPage
    inventory_page = SauceDemoInventoryPage(pagina_login)

    #Verificar a página de produtos
    expect(inventory_page.inventory_list).to_be_visible()
        
    nomes_produtos = inventory_page.get_product_names()
   
    produto_escolhido = "Sauce Labs Backpack"
    assert produto_escolhido in nomes_produtos
  
    print("Produtos:", nomes_produtos)


@pytest.mark.parametrize(
    "product_name",
    ["Sauce Labs Backpack"]
)
@pytest.mark.usefixtures("configuracao_teste")


def test_adicionar_produto_ao_carrinho(pagina_login: Page, product_name):
    # 1. Instanciando as 2 páginas passando o objeto 'page' para elas
    
        login_page = SauceDemoLoginPage(pagina_login)
    
        login_page.navigate()
    
        login_page.login("standard_user", "secret_sauce")
    
    #Criar o objeto inventoryPage
        inventory_page = SauceDemoInventoryPage(pagina_login)

    #Verificar a página de produtos
        expect(inventory_page.inventory_list).to_be_visible()

    #Adicionar produto ao carrinho
    
        inventory_page.add_product_to_cart(product_name)
        expect(inventory_page.shopping_cart_badge).to_have_text("1")
        
        print ('adicionei item ao carrinho')

@pytest.mark.parametrize(
    "product_name",
    ["Sauce Labs Backpack",
        "Sauce Labs Bike Light"]
)

@pytest.mark.usefixtures("configuracao_teste")
def test_verificar_produto_no_carrinho(pagina_login: Page, product_name):
             
        # 1. Criar objeto da página de login
             login_page = SauceDemoLoginPage(pagina_login)

        # 2. Abrir o site e realizar login 
             login_page.navigate()
             login_page.login("standard_user", "secret_sauce")
         
        # 3. Criar objeto da página de produtos
             inventory_page = SauceDemoInventoryPage(pagina_login)
     
        # 4. Verificar se a página de produtos está visível
             expect(inventory_page.inventory_list).to_be_visible()
        
        # 5. Adicionar produto ao carrinho
             inventory_page.add_product_to_cart(product_name)

        # 6. Verificar o contador do carrinho
             expect(inventory_page.shopping_cart_badge).to_have_text("1")

        # 7. Abrir o carrinho  
             inventory_page.open_cart()

        # 8. Criar o objeto da página do carrinho
             cart_page = SauceDemoCartPage(pagina_login)

        # 9. Aguardar o nome do produto aparecer
             expect(cart_page.product_names.first).to_be_visible()

        # 10. Obter a lista dos produtos do carrinho
             nomes_no_carrinho = cart_page.get_cart_product_names()

        # 11. Validar se o produto escolhido está no carrinho
             assert product_name in nomes_no_carrinho


@pytest.mark.usefixtures("configuracao_teste")             
def test_adicionar_dois_produtos_ao_carrinho(pagina_login: Page):

          # 1. Criar objeto da página de login
               login_page = SauceDemoLoginPage(pagina_login)
  
          # 2. Abrir o site e realizar login 
               login_page.navigate()
               login_page.login("standard_user", "secret_sauce")
           
          # 3. Criar objeto da página de produtos
               inventory_page = SauceDemoInventoryPage(pagina_login)
       
          # 4. Aguardar a lista de produtos
               expect(inventory_page.inventory_list).to_be_visible()

          # 5. Definir os produtos escolhidos
               produtos_escolhidos = [
               "Sauce Labs Backpack",
               "Sauce Labs Bike Light"]

          # 6. Adicionar os dois produtos utilizando FOR
               for produto in produtos_escolhidos:
                   inventory_page.add_product_to_cart(produto)

          # 7. Verificar o contador do carrinho  
               expect(inventory_page.shopping_cart_badge).to_have_text("2")
  
          # 8. Abrir o carrinho  
               inventory_page.open_cart()
  
          # 9. Criar o objeto da página do carrinho
               cart_page = SauceDemoCartPage(pagina_login)  

          # 10. Aguardar os produtos aparecerem
               expect(cart_page.product_names.first).to_be_visible()

          # 11. Verificar a quantidade de produtos
               expect(cart_page.product_names).to_have_count(2)
       
          # 12. Obter os nomes dos produtos do carrinho
               nomes_no_carrinho = cart_page.get_cart_product_names()
       
          # 13. Verificar se os dois produtos escolhidos estão presentes no carrinho
               assert set(nomes_no_carrinho) == set(produtos_escolhidos)

@pytest.mark.usefixtures("configuracao_teste")             
def test_remover_produto_do_carrinho(pagina_login: Page):

          # 1. Criar objeto da página de login
               login_page = SauceDemoLoginPage(pagina_login)
  
          # 2. Abrir o site e realizar login 
               login_page.navigate()
               login_page.login("standard_user", "secret_sauce")
           
          # 3. Criar objeto da página de produtos
               inventory_page = SauceDemoInventoryPage(pagina_login)
       
          # 4. Aguardar a lista de produtos
               expect(inventory_page.inventory_list).to_be_visible()

          # 5. Definir os produtos escolhidos
               produtos_escolhidos = [
               "Sauce Labs Backpack",
               "Sauce Labs Bike Light"]

          # 6. Adicionar os dois produtos utilizando FOR
               for produto in produtos_escolhidos:
                   inventory_page.add_product_to_cart(produto)

          # 7. Verificar o contador do carrinho  
               expect(inventory_page.shopping_cart_badge).to_have_text("2")
  
          # 8. Abrir o carrinho  
               inventory_page.open_cart()
  
          # 9. Criar o objeto da página do carrinho
               cart_page = SauceDemoCartPage(pagina_login)  

          # 10. Aguardar os produtos aparecerem
               expect(cart_page.product_names.first).to_be_visible()

          # 11. Verificar a quantidade de produtos
               expect(cart_page.product_names).to_have_count(2)
       
          # 12. Obter os nomes dos produtos do carrinho
               nomes_no_carrinho = cart_page.get_cart_product_names()
       
          # 13. Verificar se os dois produtos escolhidos estão presentes no carrinho
               assert set(nomes_no_carrinho) == set(produtos_escolhidos)

                  
          # 14. remover produto específico do carrinho
              # Remover somente o Backpack
               cart_page.remove_product_from_cart(
               "Sauce Labs Backpack"
)

               expect(cart_page.product_names).to_have_count(1)
               nomes_restantes = cart_page.get_cart_product_names()
               print("ccc") 
               assert nomes_restantes == ["Sauce Labs Bike Light"]
