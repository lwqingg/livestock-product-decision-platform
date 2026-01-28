# 畜禽产品流通决策建议平台

基于RoBERTa模型的智能问答系统，为畜禽产品流通提供决策建议。

## 📝 项目简介

本项目是一个基于深度学习的智能决策支持系统，使用RoBERTa预训练模型为畜禽产品流通领域提供智能问答和决策建议服务。系统采用Flask框架构建Web界面，支持用户通过自然语言交互获取专业的决策建议。

## ✨ 主要特性

- 🤖 基于RoBERTa中文预训练模型
- 💬 智能问答交互界面
- 📊 畜禽产品数据分析
- 🔄 对话历史记录
- 🌐 Web可视化界面

## 🛠️ 技术栈

- **深度学习框架**: Transformers
- **Web框架**: Flask
- **前端**: HTML/CSS
- **模型**: RoBERTa-base-chinese
- **其他**: Selenium (数据采集)

## 📦 安装依赖

```bash
pip install -r requirements.txt
```

## 🚀 快速开始

### 1. 启动后端模型服务

首先确保模型服务在6006端口运行：

```bash
# 需要先启动您的模型推理服务
# 模型服务应该监听在 http://localhost:6006
```

### 2. 启动Web界面

```bash
cd 界面
python app.py
```

然后在浏览器中访问 `http://localhost:5000`

## 📁 项目结构

```
pythonProject4/
├── 界面/
│   ├── app.py              # Flask Web应用主文件
│   └── templates/
│       └── index.html      # 前端界面
├── roberta_tokenizer/      # RoBERTa分词器文件
│   ├── tokenizer.json
│   ├── vocab.txt
│   └── ...
├── data.json               # 数据文件
├── demo.py                 # 模型演示代码
├── 问答生成.py             # 问答数据生成
├── 生猪数据集.py           # 数据集处理
└── README.md              # 项目说明文档
```

## 🎯 使用说明

1. 在Web界面的输入框中输入您关于畜禽产品流通的问题
2. 点击"询问"按钮
3. 系统会基于RoBERTa模型生成专业的决策建议
4. 支持多轮对话，系统会记录对话历史

## 📊 数据集

项目使用的数据集包括：
- 生猪市场流通数据
- 畜禽产品相关问答对
- 农业信息数据

## 🔧 配置说明

- 模型服务地址: `http://localhost:6006`
- Web服务端口: `5000`
- 对话历史存储: 内存存储（重启清空）

## 📄 许可证

本项目采用 MIT 许可证，详见 [LICENSE](LICENSE) 文件。

## 👥 贡献指南

欢迎提交 Issue 和 Pull Request！

## 📧 联系方式

如有问题或建议，欢迎通过 Issue 联系。

## 🙏 致谢

- [Hugging Face Transformers](https://github.com/huggingface/transformers)
- [Flask](https://flask.palletsprojects.com/)
- [RoBERTa预训练模型](https://github.com/ymcui/Chinese-BERT-wwm)

---

⭐ 如果这个项目对您有帮助，欢迎给个Star！
