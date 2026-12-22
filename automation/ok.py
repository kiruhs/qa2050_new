from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
import pickle

driver = webdriver.Chrome()
driver.maximize_window()
driver.get('https://ok.ru/')
sleep(1)

# cookies = driver.get_cookies()
# with open("ok_cookies.pkl", 'wb') as file:
#     pickle.dump(cookies, file)
# print("Cookies successfully saved to the file")

with open("ok_cookies.pkl", 'rb') as file:
    cookies = pickle.load(file)

for cook in cookies:
    driver.add_cookie(cook)

driver.refresh()
sleep(3)
