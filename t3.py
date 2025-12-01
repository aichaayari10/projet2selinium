from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.maximize_window()

try:
    driver.get("https://practicetestautomation.com/practice-test-table/")
    wait = WebDriverWait(driver, 10)

    # 1. Wait for table
    table = wait.until(EC.presence_of_element_located((By.TAG_NAME, "table")))

    # 2. Get all rows
    rows = table.find_elements(By.CSS_SELECTOR, "tbody tr")

    print(f"Nombre de lignes trouvées : {len(rows)}")

    # 3. Vérifier si enrollments >= 10000
    all_ok = True

    for row in rows:
        cells = row.find_elements(By.TAG_NAME, "td")

        enroll_text = cells[4].text  # 5ème colonne
        numeric_enroll = int(enroll_text.replace(",", "").strip())

        print(f"Enrollments trouvés : {numeric_enroll}")

        if numeric_enroll < 10000:
            print(f"❌ Ligne invalide : {numeric_enroll} < 10000")
            all_ok = False

    if all_ok:
        print("✅ TEST PASSED : toutes les lignes ont >= 10 000 inscriptions")
    else:
        print("❌ TEST FAILED : certaines lignes sont < 10 000")

finally:
    driver.quit()
