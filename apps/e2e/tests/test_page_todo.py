import os
import unicodedata
from dotenv import load_dotenv
from playwright.sync_api import Page, expect
import re

load_dotenv()

def normalize(s: str) -> str:
    return unicodedata.normalize("NFC", s)

def test_pagina_de_tarefas_tem_titulo_tarefas(page: Page):
    page.goto(os.getenv('FRONT'))
    titulo = page.locator('[data-testid="card-title"]')
    expect(titulo).to_have_text("Tarefas")

def test_pagina_de_tarefas_com_tarefas_tem_cabecalho_com_os_campos_corretos(page: Page):
    page.goto(os.getenv('FRONT'))

    cabecalho = page.locator('[data-testid="card-table-header"]')
    cabecalho_titulos = ['Id', 'Título', 'Feito']

    expect(cabecalho.locator('th')).to_have_count(len(cabecalho_titulos))

    for indice, nome in enumerate(cabecalho_titulos):
        el = cabecalho.locator('th').nth(indice)
        expect(el).to_be_visible()
        assert normalize(el.text_content()) == normalize(nome)