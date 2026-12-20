import pytest

# Fixture q configura os argumentos do contexto do navegador, incluindo o bloqueio dos Service Workers

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "service_workers": "block"
    }

# NOSSA NOVA FIXTURE de 22112026 q demonstra o compartilhamento de uma configuração entre arquivos de teste
@pytest.fixture(scope="session")
def configuracao_teste():

    print("Preparando configuração de sessão")

    yield

    print("Finalizando configuração de sessão")