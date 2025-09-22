from dotenv import load_dotenv
import pytest
from playwright.sync_api import sync_playwright
import os

load_dotenv()

# 1. Configurar o navegador para abrir APENAS UMA VEZ por sessão de testes.
@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        yield browser
        browser.close()

# 2. Configurar a página para ser criada APENAS UMA VEZ por sessão de testes.
# Nota: O escopo agora é "session", não mais "function".
@pytest.fixture(scope="session")
def page(browser):
    page = browser.new_page()
    yield page
    page.close()

# 3. Criar uma fixture AUTOUSE para resetar a página antes de CADA TESTE.
# O escopo é "function", então ela será executada antes de cada teste.
@pytest.fixture(scope="function", autouse=True)
def reset_page(page):
    # O `yield` faz com que o código abaixo seja executado após cada teste.
    yield
    # Limpa cookies, sessionStorage e localStorage, se necessário.
    page.context.clear_cookies()
    page.context.storage_state()
    
    # Navega para a URL inicial para garantir um estado limpo.
    # É MUITO mais rápido fazer um novo `goto` na mesma página do que abrir uma nova aba.
    page.goto(os.getenv('FRONT'))