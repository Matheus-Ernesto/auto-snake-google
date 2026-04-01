import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service


# Configurar o Brave
CHROMEDRIVER_PATH = "/usr/bin/chromedriver"  # Caminho comum no Linux

options = Options()
options.binary_location = "/usr/bin/chromium-browser"  # caminho do Brave no Linux

options.add_argument("--no-sandbox")  # útil em alguns ambientes Linux

# Inicializar o driver (assumindo que o chromedriver está no PATH)
service = Service(CHROMEDRIVER_PATH)
driver = webdriver.Chrome(service=service, options=options)

# Abrir um jogo da cobra simples (playsnake.org)
url = "https://www.google.com/fbx?fbx=snake_arcade"
driver.get(url)

# Aguardar carregamento da página
time.sleep(10)

# Criar objeto ActionChains
actions = ActionChains(driver)

# Lista de teclas para um movimento circular (evita bater nas paredes rapidamente)
# Ordem: cima, direita, baixo, esquerda
direcoes = [Keys.ARROW_UP, Keys.ARROW_RIGHT, Keys.ARROW_DOWN, Keys.ARROW_LEFT]

timeBloco = 0.202
actions.send_keys(Keys.ARROW_RIGHT).perform()
time.sleep(timeBloco * 6)
actions.send_keys(Keys.ARROW_UP).perform()
time.sleep(timeBloco * 3)
actions.send_keys(Keys.ARROW_LEFT).perform()
time.sleep(timeBloco * 8)
actions.send_keys(Keys.ARROW_DOWN).perform()
time.sleep(timeBloco * 7)
try:
    while True:
        for i in range(4):
            actions.send_keys(Keys.ARROW_RIGHT).perform()
            time.sleep(timeBloco)
            actions.send_keys(Keys.ARROW_UP).perform()
            time.sleep(timeBloco * 6)
            actions.send_keys(Keys.ARROW_RIGHT).perform()
            time.sleep(timeBloco)
            actions.send_keys(Keys.ARROW_DOWN).perform()
            time.sleep(timeBloco * 6)
        actions.send_keys(Keys.ARROW_RIGHT).perform()
        time.sleep(timeBloco)
        actions.send_keys(Keys.ARROW_UP).perform()
        time.sleep(timeBloco * 7)
        actions.send_keys(Keys.ARROW_LEFT).perform()
        time.sleep(timeBloco * 8)
        actions.send_keys(Keys.ARROW_DOWN).perform()
        time.sleep(timeBloco * 7)

except KeyboardInterrupt:
    print("\nJogo interrompido pelo usuário.")
finally:
    driver.quit()