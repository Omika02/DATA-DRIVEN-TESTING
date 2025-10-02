import csv
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

# Function to perform login test
def login_test(username, password, driver):
    try:
        driver.get("https://practicetestautomation.com/practice-test-login/")
        # Clear and enter username
        user_field = driver.find_element(By.NAME, "username")
        user_field.clear()
        user_field.send_keys(username)
        # Clear and enter password
        pass_field = driver.find_element(By.NAME, "password")
        pass_field.clear()
        pass_field.send_keys(password)
        # Click submit
        driver.find_element(By.ID, "submit").click()
        time.sleep(2)  # wait for page to load

        # Check for success message
        try:
            success = driver.find_element(By.XPATH, "//h1[contains(text(),'Logged In Successfully')]")
            if success.is_displayed():
                return "PASS"
        except:
            pass

        # Check for error message
        try:
            error = driver.find_element(By.ID, "error")
            if error.is_displayed():
                return "FAIL"
        except:
            pass

        return "FAIL"
    except Exception as e:
        return f"ERROR: {str(e)}"

if __name__ == "__main__":
    driver = webdriver.Chrome()
    try:
        with open("test_data1.csv", "r") as file, open("test_results.log", "w") as log_file:
            reader = csv.DictReader(file)
            for row in reader:
                username = row["username"]
                password = row["password"]
                result = login_test(username, password, driver)
                log_entry = f"Username: {username}, Password: {password}, Result: {result}\n"
                print(log_entry.strip())
                log_file.write(log_entry)
    finally:
        driver.quit()