from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import os

URL = "https://practicetestautomation.com/practice-test-table/"

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()


# ---------------------------------------------------
# SCREENSHOTS
# ---------------------------------------------------

def take_screenshot(name):
    os.makedirs("screenshots", exist_ok=True)
    driver.save_screenshot(f"screenshots/{name}.png")


# ---------------------------------------------------
# HELPERS
# ---------------------------------------------------

def wait_filters():
    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.XPATH, "//legend[text()='Language']"))
    )
    driver.execute_script("window.scrollTo(0, 200)")


def click_xpath(xpath):
    el = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, xpath))
    )
    driver.execute_script("arguments[0].scrollIntoView(true);", el)
    el.click()


def get_rows():
    return driver.find_elements(By.XPATH, "//table[@id='courses_table']//tbody/tr")


# ---------------------------------------------------
# TEST CASES
# ---------------------------------------------------

# TT-05 : No results
def tt05_no_results():
    try:
        driver.get(URL)
        wait_filters()

        click_xpath("//legend[text()='Language']/following::label[input[@value='Java']]/input")
        click_xpath("//legend[text()='Level']/following::label[input[@value='Beginner']]/input")
        click_xpath("//legend[text()='Level']/following::label[input[@value='Intermediate']]/input")
        click_xpath("//legend[text()='Level']/following::label[input[@value='Advanced']]/input")

        msg = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "noData"))
        ).text.strip()

        if msg == "No matching courses.":
            take_screenshot("TT05_PASS")
            return True

        return False

    except Exception as e:
        print("TT-05:", type(e).__name__)
        return False


# TT-06 : Reset
def tt06_reset_button():
    try:
        driver.get(URL)
        wait_filters()

        click_xpath("//legend[text()='Language']/following::label[input[@value='Python']]/input")

        click_xpath("//button[normalize-space()='Reset']")

        is_default = driver.find_element(
            By.XPATH, "//legend[text()='Language']/following::label[input[@value='Any']]/input"
        ).is_selected()

        if is_default:
            take_screenshot("TT06_PASS")
            return True

        return False

    except Exception as e:
        print("TT-06:", type(e).__name__)
        return False


# TT-07 : Sort by enrollments
def tt07_sort_enrollments():
    try:
        driver.get(URL)
        wait_filters()

        select = Select(WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "sortBy"))
        ))
        select.select_by_value("col_enroll")

        rows = get_rows()
        nums = [int(r.find_element(By.XPATH, "./td[5]").text.replace(",", "")) for r in rows]
        
        if nums == sorted(nums):
            take_screenshot("TT07_PASS")
            return True

        return False

    except Exception as e:
        print("TT-07:", type(e).__name__)
        return False


# TT-08 : Sort by course name
def tt08_sort_name():
    try:
        driver.get(URL)
        wait_filters()

        select = Select(WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "sortBy"))
        ))
        select.select_by_value("col_course")

        rows = get_rows()
        names = [r.find_element(By.XPATH, "./td[2]").text.lower().strip() for r in rows]

        if names == sorted(names):
            take_screenshot("TT08_PASS")
            return True

        return False

    except Exception as e:
        print("TT-08:", type(e).__name__)
        return False


# ---------------------------------------------------
# EXECUTION
# ---------------------------------------------------

print("TT-05 :", "PASS" if tt05_no_results() else "FAIL")
print("TT-06 :", "PASS" if tt06_reset_button() else "FAIL")
print("TT-07 :", "PASS" if tt07_sort_enrollments() else "FAIL")
print("TT-08 :", "PASS" if tt08_sort_name() else "FAIL")

driver.quit()
