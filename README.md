# 智能作业提醒助手 (Homework Bot)

这是一个基于 Python 开发的命令行（CLI）待办事项管理工具。用户可以随时录入作业和截止日期，数据将持久化保存在本地 SQLite 数据库中。系统支持一键将当日到期的作业清单，通过 Webhook 自动推送到飞书群聊中，防止遗忘。

## 核心功能
- **添加作业**：在终端输入作业名称和截止日期，自动存入数据库。
- **查看清单**：按截止日期升序排列，优雅地打印所有未完成作业。
- **一键提醒**：自动计算当前日期，筛选出今日到期的作业，通过飞书机器人发送消息提醒。
- **防崩溃机制**：内置异常捕获，即使数据库文件被误删，也能自动初始化，程序不会崩溃。

## 技术栈
- **语言**：Python 3.x
- **数据库**：SQLite3 (`sqlite3` 模块)
- **网络请求**：Requests (`requests` 模块，用于与第三方 API 交互)
- **时间处理**：Datetime (`datetime` 模块)

## 项目结构
```text
homework_bot/
├── main.py          # 命令行入口与业务调度
├── database.py      # 数据库建表、增查操作封装
├── bot.py           # 飞书机器人消息推送模块
├── requirements.txt # 依赖清单
└── README.md        # 项目说明文档
```
## 快速开始
1.安装依赖
请确保你已安装python 3.在终端中运行以下命令安装所需依赖:
pip install -r requirements.txt
(如果没有requirements.txt,可以直接运行pip install requests)
2.初始化数据库
首次使用,需要初始化数据库
python main.py init
3.添加与查看作业
python main.py add "作业名" "YYYY-MM-DD"
python main.py list
4.飞书机器人配置与提醒
1.在飞书群聊中,添加自定义机器人,获取Webhook地址
2.打开bot.py, 将代码中的webhook_url替换为你自己的地址
3.运行提醒命令
python main.py remind

