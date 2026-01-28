import pandas as pd
import os
# 设置数据集文件夹路径
folder_path = "D:/数据集/价格/"

# 用于存储所有 Excel 数据的列表
all_data = []

# 遍历文件夹中的每个 Excel 文件
for file_name in os.listdir(folder_path):
    if file_name.endswith('.xlsx'):  # 确保是 Excel 文件
        file_path = os.path.join(folder_path, file_name)
        df = pd.read_excel(file_path)  # 读取 Excel 文件
        all_data.append(df)  # 将数据存储到列表中

# 合并所有数据
merged_data = pd.concat(all_data, ignore_index=True)

# 将合并后的数据写入一个新的 Excel 文件
output_file = "D:/数据集/价格/merged_data.xlsx"
merged_data.to_excel(output_file, index=False)

print("合并完成，输出文件路径为:", output_file)
