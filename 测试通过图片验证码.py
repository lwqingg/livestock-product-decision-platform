import csv
import time
from PIL import Image
import ddddocr
from selenium import webdriver
from pytesseract import pytesseract
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
#----------------打开中国农业部----------------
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
kw=driver.find_element(By.ID,"keyword")
kw.send_keys('生猪')
find=driver.find_element(By.CSS_SELECTOR, "a.searchBtn[title='查询']")
find.click()
#--------------------开始截取验证码图片--------------------
#blockUI blockMsg blockPage
# 当前打开的所有窗口
windows = driver.window_handles
# 转换到最新打开的窗口
driver.switch_to.window(windows[-1])
time.sleep(10)
def get_code():
    driver.save_screenshot("./image/页面截图.png")  # 全屏截图
    page_snap_obj = Image.open("./image/页面截图.png")  # 打开图片
    pic=driver.find_element(By.CSS_SELECTOR,'div.codeInputDialog img')#定位到验证码图片
    location=pic.location
    size=pic.size#获取宽和高
    left = location['x']*1.5 # 此处的x和y是图片验证码左上角的点再浏览器中的x轴y轴对应的值
    top = location['y']*1.5
    right = left + size['width']*1.5
    bottom = top + size['height']*1.5
# 按照提供的图片验证码的左上右下的坐标值对图片验证码进行裁剪
    image_obj=page_snap_obj.crop((left, top, right, bottom))
# 把图片强制转成RGB
    img = image_obj.convert("RGB")
    img = img.convert("L")
# 保存处理过后的验证码图片
    image_obj.save("./image/code_image.png")
# # 进行验证码识别
    ocr = ddddocr.DdddOcr(show_ad=False)
    with open('./image/code_image.png', 'rb') as f:
        img_bytes = f.read()
# # 识别后的验证码
    res = ocr.classification(img_bytes)
    return res
def get_pic():
    driver.save_screenshot("./image/页面截图.png")  # 全屏截图
    page_snap_obj = Image.open("./image/页面截图.png")  # 打开图片
    pic = driver.find_element(By.CSS_SELECTOR, 'div.codeInputDialog img')  # 定位到验证码图片
    location = pic.location
    size = pic.size  # 获取宽和高
    left = location['x'] * 1.5  # 此处的x和y是图片验证码左上角的点再浏览器中的x轴y轴对应的值
    top = location['y'] * 1.5
    right = left + size['width'] * 1.5
    bottom = top + size['height'] * 1.5
    # 按照提供的图片验证码的左上右下的坐标值对图片验证码进行裁剪
    image_obj = page_snap_obj.crop((left, top, right, bottom))
    # 把图片强制转成RGB
    img = image_obj.convert("RGB")
    img = img.convert("L")
    # 保存处理过后的验证码图片
    image_obj.save("./image/code_image.png")
def get_count():#获得表格页面数量,注意的是用获取网页元素的方法得到的页面不是全部页面
    page_elenment = driver.find_element(By.LINK_TEXT, '尾页')
    page_elenment.click()
    try:
        testing()
    except NoSuchElementException:
        pass
    count=eval(driver.find_element(By.CSS_SELECTOR,'a.act').text)
    ret_page=driver.find_element(By.XPATH,"//div[@id='dataPager']/a[contains(text(),'首页')]")
    ret_page.click()
    try:
        testing()
    except NoSuchElementException:
        pass
    return count
def testing():
    get_pic()
    input_code=input('请输入验证码：')
    code=driver.find_element(By.CSS_SELECTOR,'div.codeInputPanel input')
    code.send_keys(input_code)
    sure=driver.find_element(By.CSS_SELECTOR,'div._button')
    sure.click()
testing()
countNUM=get_count()
# for i in range(countNUM-1):
def cur_pag():
    table=driver.find_element(By.CSS_SELECTOR,'#dataTable')
    rows=table.find_elements(By.CSS_SELECTOR,'tr')
    with open('./table_data.csv',mode='a',newline='',encoding='utf-8') as file:
        writer=csv.writer(file)
        for row in rows:
            cells=row.find_elements(By.CSS_SELECTOR,'td')
            row_data = [cell.text for cell in cells]
            writer.writerow(row_data)
def next():
    next_page = driver.find_element(By.LINK_TEXT, '下一页')
    next_page.click()
    try:
        time.sleep(2)
        testing()
    except NoSuchElementException:
        pass
cur_pag()
next()
cur_pag()
next()
cur_pag()
next()
cur_pag()
next()
cur_pag()
next()
cur_pag()
next()
cur_pag()
next()
cur_pag()
time.sleep(1000)
#element=driver.find_element(By.CSS_SELECTOR,'#_block05f7-421f-ba7f-e256b img')
#print(element)