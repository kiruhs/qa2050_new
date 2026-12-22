from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from time import sleep
import pandas as pd

df = pd.read_csv('data.csv')

driver = webdriver.Chrome()
driver.get("https://web.whatsapp.com/")
input("Press Enter after scanning QR code")
sleep(3)
driver.find_element(By.XPATH, '/html/body/div[1]/div/div/div/div/div[3]/div/div[3]/'
                              'header/header/div/span/div/span/div/span/div/button/div/div/div[1]/span').click()

message = 'Hello, this is automatic message from Selenium'
sleep(1.2)

for index, row in df.iterrows():
    name = row['name']
    phone = row['phone']

search_box = driver.switch_to.active_element
search_box.send_keys(Keys.CONTROL + 'a')
search_box.send_keys(Keys.DELETE)
sleep(1.5)

search_box.send_keys(phone)
sleep(0.8)
search_box.send_keys(Keys.ENTER)
sleep(2.2)
# message_box = driver.find_element(By.XPATH,'/html/body/div[2]/div/div/div/div/div[3]/div/div[4]/div/div/'
#                                            'footer/div[1]/div/span/div/div/div/div[3]/div[1]/p')
message_box = driver.switch_to.active_element
sleep(1.1)
message_box.click()
message_box.send_keys(message)
sleep(0.5)
message_box.send_keys(Keys.ENTER)
sleep(5)