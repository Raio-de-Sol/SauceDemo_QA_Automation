import pytest
from playwright.sync_api import Page, expect
from pages.saucedemo_login_page import SauceDemoLoginPage

    # 1. NOSSA FIXTURE
@pytest.fixture
def pagina_login(page: Page):
#def pagina_login(page: Page) -> Page:

    page.goto("https://www.saucedemo.com/")

    print("Preparando página de login")
    yield page
    print("Finalizando fixture de login")

@pytest.mark.usefixtures("configuracao_teste")
@pytest.mark.parametrize(
    "usuario, senha, tipo_resultado, retorno",
    [
        ("standard_user", "secret_sauce", "", "Login Realizado com Sucesso"),
        ("standard_user", "999999", "erro", "Username and password do not match any user in this service"),
        ("usuario", "secret_sauce", "erro","Username and password do not match any user in this service"),
        ("locked_out_user", "secret_sauce", "erro", "Epic sadface: Sorry, this user has been locked out.")
    
          ],
    # Os nomes devem identificar cada cenário, não cada parâmetro

    ids=["login_sucesso", "senha_incorreta", "usuario_incorreto", "usuario_bloqueado"]
)

def test_login_com_diferentes_credenciais(pagina_login: Page, usuario, senha, tipo_resultado, retorno):
    
    login_page = SauceDemoLoginPage(pagina_login)

    login_page.navigate()

    login_page.login(usuario, senha)

    # usando expect nas 2 validações     
    if tipo_resultado == "erro":
    
        expect(login_page.error_message).to_be_visible()
   
        expect(login_page.error_message).to_contain_text(retorno)

    else:
        expect(login_page.page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )