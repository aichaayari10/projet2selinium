from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

service = Service()
driver = webdriver.Chrome(service=service)
driver.maximize_window()

url = "https://practicetestautomation.com/practice-test-table/"

def reset_filters():
    """Désélectionne tous les filtres avant un test."""
    checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox']")
    for cb in checkboxes:
        if cb.is_selected():
            cb.click()
    # reset dropdown to default
    dropdown = driver.find_element(By.ID, "enrollments")
    dropdown.click()
    driver.find_element(By.XPATH, "//option[contains(text(),'All levels')]").click()
    time.sleep(1)

def check(test_id, expected_exception, func):
    try:
        func()
        print(test_id, "PASS")
    except expected_exception:
        print(test_id, "FAIL")
    except Exception as e:
        print(test_id, f"FAIL (Autre exception: {type(e).__name__}: {e})")


# --------------------------------------------------------------------
# TC-01 : Language filter = Java
# --------------------------------------------------------------------
def tc_01_language_java():
    driver.get(url)

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//h2[text()='Automation Courses']"))
    )

    reset_filters()  # <<< obligatoire

    # Select Java
    java_radio = driver.find_element(By.XPATH, "//label[contains(.,'Java')]/input")
    java_radio.click()

    time.sleep(1)

    rows = driver.find_elements(By.XPATH, "//table/tbody/tr")

    if len(rows) == 0:
        raise Exception("No rows found after filter!")

    for row in rows:
        lang = row.find_element(By.XPATH, "./td[3]").text.strip()
        if lang != "Java":
            raise Exception(f"Found non-Java course: {lang}")


check("TC-01", Exception, tc_01_language_java)


# --------------------------------------------------------------------
# TC-02 : Level = Beginner only
# --------------------------------------------------------------------
def tc_02_level_beginner():
    driver.get(url)

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//h2[text()='Automation Courses']"))
    )

    reset_filters()  # <<< obligatoire

    # Uncheck Intermediate & Advanced
    intermediate = driver.find_element(By.XPATH, "//label[contains(.,'Intermediate')]/input")
    advanced = driver.find_element(By.XPATH, "//label[contains(.,'Advanced')]/input")

    if intermediate.is_selected():
        intermediate.click()
    if advanced.is_selected():
        advanced.click()

    time.sleep(1)

    rows = driver.find_elements(By.XPATH, "//table/tbody/tr")
    if len(rows) == 0:
        raise Exception("No rows found after filter!")

    for row in rows:
        level = row.find_element(By.XPATH, "./td[4]").text.strip()
        if level != "Beginner":
            raise Exception(f"Found non-Beginner course: {level}")


check("TC-02", Exception, tc_02_level_beginner)


# --------------------------------------------------------------------
# TC-03 : Min enrollments = 10,000+
# --------------------------------------------------------------------
def tc_03_min_enrollments():
    driver.get(url)

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//h2[text()='Automation Courses']"))
    )

    reset_filters()  # <<< obligatoire

    dropdown = driver.find_element(By.ID, "enrollments")
    dropdown.click()

    option = driver.find_element(By.XPATH, "//option[contains(text(),'10,000+')]")
    option.click()

    time.sleep(1)

    rows = driver.find_elements(By.XPATH, "//table/tbody/tr")
    if len(rows) == 0:
        raise Exception("No rows returned after filter!")

    for row in rows:
        enroll_text = row.find_element(By.XPATH, "./td[5]").text.strip()
        enroll_int = int(enroll_text.replace(",", ""))

        if enroll_int < 10000:
            raise Exception(f"Course with enrollments < 10000 found: {enroll_int}")


check("TC-03", Exception, tc_03_min_enrollments)


driver.quit()
