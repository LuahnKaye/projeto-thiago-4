import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

def test_verificar_site_e_autoria():
    """
    Testa o acesso a um site de demonstração e valida sua exibição, 
    provando a execução através da impressão do nome do autor (Luahn).
    """
    # Adicionando a identificação solicitada no requisito do trabalho
    print("\n-------------------------------------------------")
    print("Teste executado por Luahn")
    print("-------------------------------------------------\n")
    
    # Configurar as opções do Chrome para rodar de forma invisível/eficiente no container
    opcoes_chrome = Options()
    opcoes_chrome.add_argument('--headless')
    opcoes_chrome.add_argument('--no-sandbox')
    opcoes_chrome.add_argument('--disable-dev-shm-usage')
    
    # Conectando ao Selenium Standalone rodando no outro container
    # O hostname 'selenium' é resolvido pela rede configurada no docker-compose
    driver = webdriver.Remote(
        command_executor='http://selenium:4444/wd/hub',
        options=opcoes_chrome
    )
    
    try:
        # Acessando o site de demonstração
        driver.get("https://example.com")
        
        # Obtendo o título da página
        titulo_pagina = driver.title
        print(f"Página acessada com sucesso! Título capturado: '{titulo_pagina}'")
        
        # Validando se a palavra 'Example' está no título (asserção simples)
        assert "Example" in titulo_pagina
        
        print("Validação concluída: O site carregou corretamente e a asserção passou!")
        
    finally:
        # Sempre fechar a sessão do navegador
        driver.quit()
