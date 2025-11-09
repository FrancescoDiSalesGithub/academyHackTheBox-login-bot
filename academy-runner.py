from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

import yaml

username=""
password=""

try:

    print("opening settings.yml file")

    with open("settings.yml","r") as yaml_file:
        credentials = yaml.safe_load(yaml_file)
        username = credentials["username"]
        password = credentials["password"]

    print("credentials loaded")

except Exception as e:
    print("error while opening file")
    print(e.__cause__)

try:
    driver = webdriver.Firefox()
    driver.get("https://academy.hackthebox.com/")

    links = driver.find_elements(by=By.CLASS_NAME, value="mr-xxl-16")

    for item in links:
        if item.get_attribute("href").startswith("https://academy.hackthebox.com/dashboard"):
            item.click()
            break

    driver.implicitly_wait(20)

    loginEmail = driver.find_element(by=By.ID, value="loginEmail")
    loginEmail.send_keys(str(username))
    loginPassword = driver.find_element(by=By.ID, value="loginPassword")
    loginPassword.send_keys(str(password))
    loginPassword.send_keys(Keys.RETURN)

except Exception as e:
    print("error while loading driver")
    print(e.__cause__)
