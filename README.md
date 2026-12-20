# SauceDemo QA Automation

## Apresentação do projeto

SauceDemo QA Automation é um projeto de automação
de testes funcionais de interface (UI) aplicado à
plataforma de demonstração SauceDemo, que simula
o funcionamento de um e-commerce.

A aplicação permite realizar operações como login,
seleção de produtos, inclusão e remoção de itens
do carrinho, além de finalizar ou cancelar o processo
de compra.

## Objetivo

O objetivo do projeto é validar os principais fluxos
de navegação e compra, contemplando cenários
positivos e negativos, verificando se a aplicação
apresenta os resultados esperados em cada etapa.

## Tecnologias e abordagens utilizadas

- Python
- Pytest (Fixtures, Parametrize e Assertions)
- Playwright (automação de navegadores)
- Page Object Model (POM)
- Chromium

## Cenários de testes automatizados

### 1. Login
- Login com credenciais válidas.
- Login com senha incorreta.
- Login com usuário incorreto.
- Login com usuário bloqueado.

### 2. Inventário e carrinho
- Listagem de produtos.
- Adição de produtos ao carrinho.
- Verificação dos produtos adicionados.
- Adição de múltiplos produtos.
- Remoção de um produto específico do carrinho.

### 3. Checkout
- Preenchimento dos dados do comprador.
- Validação dos campos obrigatórios.
- Finalização da compra.
- Cancelamento na etapa de informações do comprador.
- Cancelamento na etapa de resumo da compra.

### 4. Checkout Overview
- Validação do resumo da compra com um produto.
- Validação do resumo da compra com dois produtos.

## Pré-requisitos
Para executar o projeto, é necessário ter instalado:

- Python 3.14.7
- Git
- Navegador Chromium (instalado via Playwright)

As instruções de instalação e execução foram preparadas para Windows PowerShell.

## Instalação

### 1. Clonar o repositório

```bash
git clone https://github.com/Raio-de-Sol/SauceDemo_QA_Automation.git
```

### 2. Acessar a pasta do projeto

```bash
cd SauceDemo_QA_Automation
```

### 3. Criar o ambiente virtual

```bash
py -3.14 -m venv venv
```

### 4. Ativar o ambiente virtual

```bash
.\venv\Scripts\Activate.ps1
```
### 5. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```
### 6. Instalar o navegador Chromium

```bash
python -m playwright install chromium
```

## Execução dos testes

Para executar todos os testes automatizados:

```bash
python -m pytest -v
```
## Estrutura do projeto

O projeto utiliza o padrão Page Object Model (POM),
organizando os elementos e ações das páginas
separadamente dos arquivos de testes.

```text
SauceDemo_QA_Automation/
│
├── pages/
│   ├── saucedemo_login_page.py
│   ├── saucedemo_inventory_page.py
│   ├── saucedemo_cart_page.py
│   ├── saucedemo_checkout_info_page.py
│   ├── saucedemo_checkout_overview_page.py
│   └── saucedemo_checkout_complete_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_checkout.py
│   └── test_checkout_overview.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## Resultados dos testes

Na última execução da suíte automatizada,
foram obtidos os seguintes resultados:

- Total de testes: 19
- Testes aprovados: 19
- Testes reprovados: 0
- Warnings: 0
- Navegador utilizado: Chromium

### Distribuição dos testes por área funcional

| Área funcional | Quantidade de testes |
|---|---:|
| Login | 4 |
| Inventário e carrinho | 6 |
| Checkout | 7 |
| Checkout Overview | 2 |
| **Total** | **19** |
