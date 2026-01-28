import json
import re
import pandas as pd
df = pd.read_excel("D:/数据集/猪/merged_data.xlsx")  # 将 'your_excel_file.xlsx' 替换为你的文件路径
length= len(df)
print(length)
# 打印 Excel 文件内容
print(type(df))
row_data = df.iloc[0].values.tolist()
row_string = str(row_data)
print(row_string)