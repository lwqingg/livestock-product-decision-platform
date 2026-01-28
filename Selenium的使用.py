'''
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driv= webdriver.Edge()
driv.get("http://www.baidu.com")
kw=driv.find_element(By.ID,'kw')#通过id查找网页元素
kw.send_keys('长城')
butten=driv.find_element(By.CSS_SELECTOR,'#su')
butten.click()
time.sleep(5)
'''

import time
from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
'''
driver = webdriver.Edge()
driver.get('https://fanyi.youdao.com/')
driver.maximize_window()
try:
    # close = WebDriverWait(driver, 10).until(
    #     EC.element_to_be_clickable((By.CSS_SELECTOR, '.close'))
    # )#等待最多10秒后查找到.close元素，如果超时或发生其他错误，会打印出错信息并关闭浏览器，否则可能会因为元素加载不完全报错
    # close.click()#用于清除初次进入网页的广告弹窗，有时会有，有时没有，可能是网站cookie记录了之前的行为，就不再有广告弹窗，初次使用时需要运行此段代码
    input=WebDriverWait(driver,10).until(
        EC.element_to_be_clickable((By.ID,'js_fanyi_input'))
    )
    input.send_keys('我喜欢学英语')
except Exception as e:
    print("出错：", e)
    driver.quit()
# time.sleep(1)#等待页面全部加载出以后再进行输入，也可以跟上面一样使用try语句
# input=driver.find_element(By.CSS_SELECTOR,'#js_fanyi_input')#找到翻译输入框
# input.send_keys('我爱学英语')#输入要翻译的文字
time.sleep(3)
text=driver.find_element(By.CSS_SELECTOR,'span.tgt.color_text_1')#js_fanyi_output_resultOutput#text的id
print(text.text)
#driver.quit()#关闭浏览器
#driver.close()#关闭当前网站窗口
time.sleep(1000)
'''
#----------------实例爬取当当网----------------------
driver=webdriver.Edge()
driver.get('https://www.dangdang.com/')
driver.maximize_window()
#time.sleep(2)
driver.implicitly_wait(30)#等待网页加载元素，最30秒，跟sleep是一个效果
input=driver.find_element(By.CSS_SELECTOR,'#key_S')#定位输入框
input.send_keys('科幻')
#time.sleep(2)#有些时候加载速度快就不需要sleep来等待网页元素加载，有些时候加载速度慢就需要sleep来等待网页加载
butten=driver.find_element(By.CSS_SELECTOR,"input.button[dd_name='搜索按钮']")#定位搜索按钮，也可以通过上一级的id然后再定位class
butten.click()
i=1
for a in range(100):
    shopList=driver.find_elements(By.CSS_SELECTOR,".shoplist li")
    for li in shopList:
        print(i,'  ',li.find_element(By.CSS_SELECTOR,'a').get_attribute('title'),end='\t')
        print('现价:',li.find_element(By.CSS_SELECTOR,'.search_now_price').text,end=' ')
        try:
            print("(原价:", li.find_element(By.CSS_SELECTOR, '.search_pre_price').text, ")")  # 有些书是预定书，没有原价标签，可能会报错
        except NoSuchElementException:
            print("(原价:", li.find_element(By.CSS_SELECTOR, '.search_now_price').text, ")")
        i=i+1
    if a<99:
        butten=driver.find_element(By.LINK_TEXT,'下一页')
        butten.click()
time.sleep(10000)






