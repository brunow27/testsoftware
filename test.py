import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import subprocess  # necessário para ocultar console

class TesteCondicional(unittest.TestCase):
    def setUp(self):
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")

        # Evita que o console do ChromeDriver apareça no Windows
        service = Service(
            ChromeDriverManager().install(),
            creationflags=subprocess.CREATE_NO_WINDOW
        )

        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        self.wait = WebDriverWait(self.driver, 10)
        self.driver.get("file:///C:/Users/bruno.marcelino/Documents/TesteSoftware/index_ex.html")

    def tearDown(self):
        """Fecha o navegador após os testes"""
        time.sleep(2)
        self.driver.quit()

    def test_fluxo_condicional(self):
        driver = self.driver
        wait = self.wait

        # --------- CENÁRIO 1: NÚMERO POSITIVO ---------
        numero = 10
        print(f"\n[TESTE] Inserindo {numero} e executando o teste...")

        user_input = driver.find_element(By.ID, "userInput")
        user_input.send_keys(str(numero))
        driver.find_element(By.CSS_SELECTOR, "button.bg-blue-600").click()
        time.sleep(2)

        if numero > 0:
            print("Número é positivo — deve exibir a Página A.")
            page_a = wait.until(EC.visibility_of_element_located((By.ID, "page-a")))
            self.assertTrue(page_a.is_displayed(), "Página A não foi exibida corretamente.")
            # Volta para página inicial
            driver.find_element(By.CSS_SELECTOR, "#page-a button").click()
        else:
            print("Número é zero ou negativo — deve exibir a Página B.")
            page_b = wait.until(EC.visibility_of_element_located((By.ID, "page-b")))
            self.assertTrue(page_b.is_displayed(), "Página B não foi exibida corretamente.")
            driver.find_element(By.CSS_SELECTOR, "#page-b button").click()
        time.sleep(2)

        # --------- CENÁRIO 2: NÚMERO NEGATIVO ---------
        numero = -5
        print(f"\n[TESTE] Inserindo {numero} e executando o teste...")

        user_input = driver.find_element(By.ID, "userInput")
        user_input.send_keys(str(numero))
        driver.find_element(By.CSS_SELECTOR, "button.bg-blue-600").click()
        time.sleep(2)

        if numero > 0:
            print("Número é positivo — deve exibir a Página A.")
            page_a = wait.until(EC.visibility_of_element_located((By.ID, "page-a")))
            self.assertTrue(page_a.is_displayed(), "Página A não foi exibida corretamente.")
            driver.find_element(By.CSS_SELECTOR, "#page-a button").click()
        else:
            print("Número é zero ou negativo — deve exibir a Página B.")
            page_b = wait.until(EC.visibility_of_element_located((By.ID, "page-b")))
            self.assertTrue(page_b.is_displayed(), "Página B não foi exibida corretamente.")
            driver.find_element(By.CSS_SELECTOR, "#page-b button").click()
        time.sleep(2)

        print("\n✅ Todos os testes foram executados com sucesso!\n")


if __name__ == "__main__":
    unittest.main()
