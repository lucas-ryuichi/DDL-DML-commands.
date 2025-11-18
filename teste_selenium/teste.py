from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time



driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.saucedemo.com/")
driver.maximize_window()
time.sleep(2)

driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

time.sleep(2)
print("Título:", driver.title)
try:
    header = driver.find_element(By.CLASS_NAME, "title").text
    if header == "Products":
        print("✅ TESTE BEM-SUCEDIDO: Login efetuado e página de produtos carregada.")
    else:
        print(f"❌ TESTE FALHOU: Logado, mas cabeçalho inesperado: {header}")

except Exception:
    print("❌ TESTE FALHOU: Não foi possível encontrar o cabeçalho após o login.")
driver.quit()

