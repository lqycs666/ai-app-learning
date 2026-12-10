import requests
                                                        # RAG就是检索+增强+生成
                                                        # "增强"（Augmented）的意思就是：模型自己的记忆不够，用外部资料给它加料
api_key = "你的deepseek key"
url = "https://api.deepseek.com/chat/completions"
headers = {
    "Authorization":f"Bearer {api_key}",      # Bearer 后面是空格，然后是api,如果不加空格就会连在一起因为前面有f，字符串连接
    "Content-Type":"application/json"
}
knowledge="""
《掌心项目》设定：
-主角叫：李浩，性格内敛
-女主叫：林雪，性格温柔
-李浩在画面左侧，林雪在画面右侧
"""                                           # 三引号就是跨行写字符串，双引号每次换行都会生成新的双引号，三引号更加方便
messages =[{
    "role":"system","content":"你只根据用户提供的资料回答问题。资料里没有你就回答:'资料中没有找到',不要编造。",
    "role":"user","content":f"这是提供的资料\n{knowledge}。"}     # f 的作用：让这个字符串变成 f-string（格式化字符串）加了fnowledge就是变量
                                                                 # 没有f nowledge就是nowledge这几个字母
    ]
while True:
    user = input("请输入问题")
    if user == "退出":
        break
    messages.append({"role":"user","content":user})
    data = {"model":"deepseek-chat","messages":messages}
    resp = requests.post(url,headers=headers,json=data)
    result= resp.json()
    answer = result["choices"][0]["message"]["content"]
    messages.append({"role":"assistant","content":answer})
    print(answer)