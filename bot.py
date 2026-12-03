import requests
import json
def send_message(text):
    webhook_url = "https://open.feishu.cn/open-apis/bot/v2/hook/a524c6e4-4fae-42c4-b9e0-10859b4efa0f"
    headers = {
        "Content-Type": "application/json"
    }
    data = {
        "msg_type": "text",
        "content": {
            "text": text
        }
    }
    response = requests.post(webhook_url, headers=headers, data=json.dumps(data))
    if response.status_code == 200:
        print("消息发送成功")
    else:
        print(f"发送失败, 错误代码: {response.status_code}")

if __name__ == "__main__":
        send_message("你好,我是新来的机器人")