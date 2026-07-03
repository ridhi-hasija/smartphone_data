from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

s = Service(r"C:\Users\DELL\Desktop\chromedriver.exe")
options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(service=s, options=options)
driver.get("https://www.smartprix.com/mobiles")  # wait for filters to load

# Locate the actual checkbox input (better than span)
checkbox = driver.find_element(By.XPATH, "//input[@type='checkbox'][1]")
checkbox.click()  # wait for the page to update after clicking

old_height = driver.execute_script("return document.body.scrollHeight")
while True:
    driver.find_element(By.XPATH, "//*[@id='app']/main/div[1]/div[2]/div/div[3]").click()
    time.sleep(2)
    new_height = driver.execute_script("return document.body.scrollHeight")
    if new_height == old_height:
        break
    old_height = new_height

html = driver.page_source
with open('smartprix.html', 'w', encoding='utf-8') as f:
    f.write(html)



