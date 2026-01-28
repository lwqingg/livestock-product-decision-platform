import csv
import time
from PIL import Image
import ddddocr
from selenium import webdriver
from pytesseract import pytesseract
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

driver=webdriver.Edge()
driver.get('https://www.moa.gov.cn/')
driver.implicitly_wait(10)
driver.maximize_window()
safe_butten=driver.find_element(By.CSS_SELECTOR,'#details-button')
safe_butten.click()
continue_go=driver.find_element(By.LINK_TEXT,'继续访问 www.moa.gov.cn (不安全)')
continue_go.click()
dataSearch=driver.find_element(By.LINK_TEXT,'数据')
dataSearch.click()
datePlatform=driver.find_element(By.CSS_SELECTOR,'div.xxptArea')
datePlatform.click()
# 当前打开的所有窗口
windows = driver.window_handles
# 转换到最新打开的窗口
driver.switch_to.window(windows[-1])
driver.find_element(By.CSS_SELECTOR,'#details-button').click()
driver.find_element(By.CSS_SELECTOR,'#proceed-link').click()
#进入信息平台
time.sleep(1000)