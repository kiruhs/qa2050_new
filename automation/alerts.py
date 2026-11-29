from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://vinothqaacademy.com/alert-and-popup/")
sleep(5)

driver.find_element(By.NAME, 'alertbox').click()
sleep(2)
alert_obj = driver.switch_to.alert
print(alert_obj.text)
sleep(1)
alert_obj.accept()
sleep(2)
# try:
#     assert alert_obj.text == 'I am an alert box!'
#     print("test passed")
# except AssertionError:
#     print("Test failed")
# sleep(3)

driver.find_element(By.NAME, 'confirmalertbox').click()
sleep(2)
confirm_obj = driver.switch_to.alert
print(confirm_obj.text)
# confirm_obj.accept()
confirm_obj.dismiss()
sleep(3)

driver.find_element(By.NAME, 'promptalertbox1234').click()
sleep(1)
prompt_obj = driver.switch_to.alert
print(prompt_obj.text)
prompt_obj.send_keys("No")
sleep(1)
prompt_obj.accept()
answer = driver.find_element(By.ID, 'demoone')
print(answer.text)

sleep(4)