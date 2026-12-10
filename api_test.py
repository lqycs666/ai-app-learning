import requests   # request 专门发送http请求的库
                  # 调 API 的"三件套"是什么？各自负责什么？
                  # 1. url  接口地址 2. headers 请求头 3. data 请求体

api_key = "你的deepseek key"   # apikey

url = "https://api.deepseek.com/chat/completions"   # 接口地址，deepseek云端服务器的地址
headers = {   # 随用户问题一同发送给模型的信息，告诉服务器，这个请求是由哪个用户发出的，发送的数据类型
    "Authorization": f"Bearer {api_key}",    # 作用是告诉服务器，这个请求是由哪个用户发出的
    "Content-Type": "application/json"       # 作用是告诉服务器，发送的数据类型   application/json 表示发送的是json格式的数据
                                            # application表示应用数据，json表示json格式的数据。 json就是应用数据的类型
                                            # Content-Type  就是一个格式，格式就是 “大类/具体格式”，比如图片格式是image/png
}
massages = []   # 聊天记录，也就是上下文记忆，用来保存用户和AI的对话记录  列表，列表中的数据是字典
while True:
    user = input("输入问题")
    if user == "退出":
        break
    massages.append({"role": "user", "content": user})     # 说明是谁说的“role”：“user”表示用户（固定格式）告诉模型是谁在提问题
                                                           # “content”表示内容，也就是用户输入的内容

    data = {
    "model": "deepseek-chat","messages":massages             # 指定模型回答，messages是聊天记录。这里是复数messages代表多条，它是列表
                                                             # massages在第一次中就是用户输入的问题
}
    resp = requests.post(url, headers=headers, json=data)    # 发送请求 调用request库方法post 发送请求，url是接口地址，
                                                             # headers是请求头，data是发送的数据
                                                             # post（url） url是必要参数
                                                             # 后续的可以用request中的关键字不用在乎顺序。例如json=data
    result = resp.json()                                     # resp.json() 将返回的json格式的数据转化为python中的字典
                                                             # json()方法的作用就是转化为字典，不过是json格式的
    answer = result["choices"][0]["message"]["content"]      # 在返回的数据中取出"choices"键的值，"choices"的值是一个列表
                                                             # choices[0]取出列表的第一个元素，是一个字典
                                                             # 再取出"content"键的值，也就是本次的回答
                                                             # 这里是message是单数，也就是一条，因为回答的字典就一个信息
    answers = result["id"] 
    print("AI",answer,"本次请求的编号是：",answers)                                       # 输出回答
    massages.append({"role":"assistant","content":answer})   # "role":"assistant"表示ai的身份，将ai的回答写入列表massages中




# 以下是请求返回的数据有那些东西，需要取什么东西

#     result = {
#     "id": "chatcmpl-xxx",          # 这次请求的编号
#     "object": "chat.completion",
#     "created": 1764558900,         # 时间戳
#     "model": "deepseek-chat",      # 用了哪个模型
#     "choices": [                   # ← 这就是你问的 choices
#         {
#             "index": 0,            # 第几条候选
#             "message": {           # 这条候选的内容
#                 "role": "assistant",
#                 "content": "我是DeepSeek..."
#             },
#             "finish_reason": "stop"  # 为什么停（stop=正常说完）
#         }
#     ],
#     "usage": {                     # 用量（花了多少 token）
#         "prompt_tokens": 10,
#         "completion_tokens": 8,
#         "total_tokens": 18
#     }
# }