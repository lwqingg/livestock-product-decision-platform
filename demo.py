# 一个模型实例
# import gradio as gr
# from transformers import pipeline
# gr.Interface.from_pipeline(pipeline("question-answering", model="uer/roberta-base-chinese-extractive-qa")).launch()
##############################################pipeline
#from transformers.pipelines import SUPPORTED_TASKS
#from transformers import *
# for k,v in SUPPORTED_TASKS.items():
#     print(k,v)
#pipe=pipeline('text-classification',model='uer/roberta-base-finetuned-dianping-chinese',device=0)
#print(pipe('天气真不错'))
############################################tokenizer
from transformers import AutoTokenizer
sen='弱小的我也有大梦想!'
# tokenizer=AutoTokenizer.from_pretrained("uer/roberta-base-finetuned-dianping-chinese")
# tokenizer.save_pretrained("./roberta_tokenizer")#将模型下载到本地
tokenizer=AutoTokenizer.from_pretrained("./roberta_tokenizer/")#默认加载的是fast_tokenizer,可以通过设置参数use_fast=False来使用slow_tokenizer
tokens = tokenizer.tokenize(sen)
print(tokens)
# print(tokenizer.vocab)#查看词典
ids = tokenizer.convert_tokens_to_ids(tokens)#将词序列转换为id序列
print(ids)
tokens = tokenizer.convert_ids_to_tokens(ids)# 将id序列转换为token序列
print(tokens)
# 将token序列转换为string
str_sen = tokenizer.convert_tokens_to_string(tokens)
print(str_sen)
# 将字符串直接换为id序列，又称之为编码
ids = tokenizer.encode(sen, add_special_tokens=False)
print(ids)
# 将id序列转换为字符串，又称之为解码
str_sen = tokenizer.decode(ids, skip_special_tokens=False)
print(str_sen)
input=tokenizer.encode_plus(sen,padding="max_length", max_length=15)
print(input)
input1=tokenizer(sen,padding="max_length", max_length=15)
print(input1)
sens1 = ["弱小的我也有大Dreaming",
        "有梦想谁都了不起",
        "追逐梦想的心，比梦想本身，更可贵"]
res = tokenizer(sens1)
res2=tokenizer(sens1,return_offsets_mapping=True)
print(res2)
print(res)
from peft import IA3Config, TaskType, get_peft_model
config=IA3Config(task_type=TaskType.C)
