from cffi.cffi_opcode import CLASS_NAME
from selenium.webdriver.common.by import By
from time import sleep
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
import undetected_chromedriver as uc


options = uc.ChromeOptions()
options.add_argument("--window-size=1920,1080")

driver = uc.Chrome(options=options)

driver.get("https://ksp.co.il/")
sleep(3)

# driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.ENTER)
driver.find_element(By.CLASS_NAME, 'ksp-cc-btn').click()
sleep(1.3)

driver.find_element(By.XPATH, '//*[@id="site-header"]/div/div/div[1]/nav/button').click()
sleep(2.7)

first = driver.find_element(By.XPATH, '/html/body/div[1]/div[3]/header/div[3]/div/div/div[1]/nav/div/ul[1]/li[1]/a/div[2]/span')
ActionChains(driver).move_to_element(first).perform()
sleep(1.2)
second = driver.find_element(By.XPATH, '/html/body/div[1]/div[3]/header/div[3]/div/div/div[1]/nav/div/ul[2]/li[3]/a/div[2]/span')
ActionChains(driver).move_to_element(second).perform()
sleep(1.5)
third = driver.find_element(By.XPATH, '/html/body/div[1]/div[3]/header/div[3]/div/div/div[1]/nav/div/ul[3]/li[1]/a/div[2]/span')
third.click()
sleep(5)