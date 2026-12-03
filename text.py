import requests#导入requests库，用来发送网络请求
#配置deep seek api 基础信息
url="https://api.deepseek.com/chat/completions"#deepseek官方接口地址
api_key="sk-your-api-key"#密钥
#设置请求头（告诉服务器发送的数据格式，以及进行身份验证）
headers={
    "Authorization":f"Bearer {api_key}",#身份验证，格式必须是 “Bearer 加上自己的密钥”
    "Content-Type":"application/json"#声明发送的数据是json格式
}
#构造要发送ai的数据
data={
    "model":"deepseek-chat",#指定模型
    "messages": [               #对话历史记录列表（多轮对话关键）
        {"role":"user", "content":"你好用一句话介绍你自己"}
    ]
}
#发送post请求，把数据打包给deepseek服务器
response=requests.post(url,headers=headers,json=data)
print("状态码:",response.status_code)#200 代表成功
#解析路径：json数据->choices列表->第0个元素->messages字典->content内容
print("ai回复:",response.json()["choices"][0]["message"]["content"])