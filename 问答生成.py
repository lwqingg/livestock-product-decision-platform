# -*- coding: utf-8 -*-
import requests
import json
import re
import pandas as pd
# 修改成自己的api key和secret key
API_KEY = "urAE5WBFwSf3JOxZjhBPZraP"
SECRET_KEY = "U1Aj6fHI5Yw14fUIXoglA10DFH0BhjS0"


def main():
    url = "https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/chat/eb-instant?access_token=" + get_access_token()
#    while (1):
    # 读取 Excel 文件
    df1 = pd.read_excel("D:/数据集/猪/merged_data.xlsx")  # 将 'your_excel_file.xlsx' 替换为你的文件路径
    length_table = len(df1)
    # 打印 Excel 文件内容
    for count in range(length_table):
        row_data = df1.iloc[count].values.tolist()
        row_string = str(row_data)
        s = "分析给出的畜禽产品流通知识，然后构造问答形式的问题库，每一条要有问有答，要充分利用知识内容，每一对问答的提问要清楚明确，答案中的数据要尽量来自表格，可以从两个方面来构造，一方面为：该畜禽品类在当时的年份在该地区的当前指标值是多少？另一方面：该畜禽在该地区为什么要消耗当前指标？每个方面生产2条有问有答的题库，同时将指标描述的更加详细，要求只输出一问一答的问题库，输出的问题和答案中不能出现‘该畜禽’和‘该指标’字样，将得到的问题和答案放到同一行，知识：" + row_string + "输出格式：问：平均饲养天数大规模肉鸡的意义是什么？ 答：平均饲养天数能让是大规模肉鸡生长发育"
#        s="分析给出的畜禽产品流通知识，然后构造问答形式的问题库，每一条要有问有答，要充分利用知识内容，每一对问答的提问要清楚明确，答案中的数据要尽量来自表格，可以从以下方面来构造，一方面为：该畜禽品类在当时的年份在该地区的当前指标值是多少？对该方面生成2条有问有答的题库，同时将指标描述的更加详细，要求只输出一问一答的问题库，输出的问题和答案中不能出现‘该畜禽’和‘该指标’字样，将得到的问题和答案放到同一行，知识：" + row_string + "输出格式：问：猪肉在2024年4月29日全国平局批发价是多少？ 答：猪肉在2024年4月29日全国平局批发价是20.24元/公斤"
        # 注意message必须是奇数条
        payload = json.dumps({
            "messages": [
                {
                    "role": "user",
                    "content": s
                }
            ]
        })
        headers = {
            'Content-Type': 'application/json'
        }
        res = requests.request("POST", url, headers=headers, data=payload).json()
        # print(type(res['result']))
        # print(res['result'])
        qa_pairs = re.findall(r'问：(.*?)\n答：(.*?)\n', res['result'], re.S)
        # 创建DataFrame
        df2 = pd.DataFrame(qa_pairs, columns=['content', 'summary'])
        # 将 DataFrame 中的每一行转为一个字典并存储在字典列表中
        dict_list = df2.to_dict(orient='records')
        print(dict_list)
        # 逐行写入 JSON 文件
        with open('output.json', 'a', encoding='utf-8') as f:
            for item in dict_list:
                json.dump(item, f, ensure_ascii=False)
                f.write('\n')  # 添加换行符，确保每行都是一个独立的字典







def get_access_token():
    """
    使用 AK，SK 生成鉴权签名（Access Token）
    :return: access_token，或是None(如果错误)
    """
    url = "https://aip.baidubce.com/oauth/2.0/token"
    params = {"grant_type": "client_credentials", "client_id": API_KEY, "client_secret": SECRET_KEY}
    return str(requests.post(url, params=params).json().get("access_token"))


if __name__ == '__main__':
    main()