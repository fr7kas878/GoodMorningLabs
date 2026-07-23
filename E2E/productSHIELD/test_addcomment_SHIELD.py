import time
import pandas as pd

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ---------------------------------------
# Uruchomienie przeglądarki
# ---------------------------------------

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

URL = "https://goodmorninglabs.pl/produkt/shield/"
driver.get(URL)

# ---------------------------------------
# Zamknięcie banera cookies
# ---------------------------------------

try:
    reject_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(., 'Odrzuć wszystkie')]")
        )
    )

    driver.execute_script("arguments[0].click();", reject_button)
    print("✓ Baner cookies zamknięty.")

except Exception:
    print("✓ Baner cookies nie został wyświetlony.")

# ---------------------------------------
# Wczytanie danych z CSV
# ---------------------------------------

df = pd.read_csv(
    "/home/student/Downloads/testimonials_shield.csv",
    sep=";",
    encoding="utf-8-sig"
)

print("Kolumny w CSV:", df.columns.tolist())

# Usunięcie ewentualnych spacji z nazw kolumn
df.columns = df.columns.str.strip()

# ---------------------------------------
# Dodawanie opinii
# ---------------------------------------

for index, row in df.iterrows():

    # Po pierwszej opinii odśwież stronę
    if index > 0:

        driver.get(URL)

        try:
            reject_button = wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//button[contains(., 'Odrzuć wszystkie')]")
                )
            )
            driver.execute_script("arguments[0].click();", reject_button)

        except Exception:
            pass

    # ---------------------------------------
    # Dane z CSV
    # ---------------------------------------

    name = row["Imię"]
    title = row["Tytuł opinii"]
    review = row["Treść opinii"]

    email = "testowaopiniaautomatyczna@gmail.com"

    # ---------------------------------------
    # Kliknięcie 5 gwiazdek
    # ---------------------------------------

    rating = wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "span[data-value='5']")
        )
    )

    driver.execute_script("arguments[0].click();", rating)

    # Dodatkowo ustawienie ukrytego pola rating = 5

    driver.execute_script("""
        document.querySelector("input[name='yith-ywar-rating']").value = "5";
    """)

    # ---------------------------------------
    # Pola formularza
    # ---------------------------------------

    name_input = wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "yith-ywar-user-name")
        )
    )

    email_input = wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "yith-ywar-user-email")
        )
    )

    title_input = wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "yith-ywar-title")
        )
    )

    review_input = wait.until(
        EC.visibility_of_element_located(
            (By.NAME, "yith-ywar-content")
        )
    )

    # ---------------------------------------
    # Czyszczenie pól
    # ---------------------------------------

    name_input.clear()
    email_input.clear()
    title_input.clear()
    review_input.clear()

    # ---------------------------------------
    # Wypełnianie formularza
    # ---------------------------------------

    name_input.send_keys(name)
    email_input.send_keys(email)
    title_input.send_keys(title)
    review_input.send_keys(review)

    # ---------------------------------------
    # Opublikowanie recenzji
    # ---------------------------------------

    submit_button = wait.until(
        EC.element_to_be_clickable(
            (
                By.CSS_SELECTOR,
                "span.submit-button.create-action[data-type='create-review']"
            )
        )
    )

    driver.execute_script("arguments[0].click();", submit_button)

    print(f"✓ Dodano opinię {index + 1}: {name}")

    # Czekamy chwilę aż formularz zostanie wysłany
    time.sleep(2)

print("\n===================================")
print("Wszystkie opinie zostały dodane.")
print("===================================")

driver.quit()