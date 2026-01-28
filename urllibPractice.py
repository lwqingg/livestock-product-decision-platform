from urllib import request
from urllib import parse
from urllib import error
'''
url='https://cplusplus.com/'
ret=request.urlopen(url)#不传数据是get请求，传入数据是post请求
# print(ret)返回的是HTTPResponse对象，需要用read（）方法读取
#print(ret.read())#读取的是bytes类型的数据,只能使用一次，再次使用就无法获取内容了
print(ret.read().decode('utf-8'))#decode('utf-8')进行解码
'''
#-----------------------------------分割线----------------------------------
'''
url='https://cplusplus.com/'
headers={
    'user-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 Edg/124.0.0.0'
}
req=request.Request(url,headers=headers)#Request()用于伪装请求头部
ret=request.urlopen(req)
print(ret.read().decode('utf-8'))
print(ret.getheaders())#获取Response Headers的全部信息
print(ret.getheader('Date'))#获取Response Headers的指定信息
'''
#------------------------分割线-----------------------
'''
url='http://www.pyqt5.cn/static/images/logo.jpg'
headers={
    'user-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36 Edg/124.0.0.0'
}
req=request.Request(url,headers=headers)
ret=request.urlopen(req)
with open('./pig.jpg','wb') as f:
    f.write(ret.read())
#另一种保存文件的方法
request.urlretrieve(url,'./picture.jpg') 
'''
#-------------实战--------------------
url='http://zdscxx.moa.gov.cn:8080/nyb/pc/frequency.jsp'
ret=request.urlopen(url)
with open('./农业.html','w') as f:
    f.write(ret.read().decode('utf-8'))
