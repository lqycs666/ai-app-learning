import requests
import json
api_key = "你的deepseek key"
url = "https://api.deepseek.com/chat/completions"
headers = {
    "Authorization":f"Bearer {api_key}",
    "Content-Type":"application/json"
}
messages = [{
    "role":"system","content":"你是一个情感判断助手。"
    "用户会发来一句话，你只输出一个 JSON 对象，包含两个字段：emotion（取值：开心/难过/生气/平静和"
    "score（1到10的整数）。不要输出 JSON 以外的任何内容。"
}]
while True:
    user = input("请输入一句话：")    #程序运行后，不退出再次运行程序，会运行失效，因为vs会在终端执行运行文件地址
                                    # 而循环中一直在input，重新运行程序运行文件地址就会成为input的输入
    if user == "退出":
        break
    messages.append({"role":"user","content":user})
    data = {"model":"deepseek-chat","messages":messages}
    resp = requests.post(url,headers=headers,json=data)
    if resp.status_code != 200:                         # 200表示请求成功，非200表示请求失败，resp.status_code获取请求状态码
                                                        # 401key失效 402余额不足 429请求频繁 500服务器错误 400请求格式错误
        print("请求失败",resp.status_code)
        print("服务器说：",resp.text)                    # resp.text获取服务器返回的字符串
        break
    result = resp.json()                            # resp.json()返回一个字典，也就是result是字典，外层的整个是字典
    answer_str = result["choices"][0]["message"]["content"]             # 把输出的内容content字符串赋值给answer_str
    try:                                                                # try except 试运行代码，try中的代码就是试运行代码，
                                                                        # 如果试运行代码有错误就运行except中的
        answer = json.loads(answer_str)                                 # 检查模型返回的内容能不能正确解析成 JSON"（防模型没按约定输出)    
        print("情绪：",answer["emotion"],"|强烈程度：",answer["score"])
    except Exception as e:                                              # Exception是所有错误的父类
                                                                        # 捕获所有错误，并起个名字 e，e是变量
        print("解析json失败",e)
        print("模型返回的是：",answer_str)
   
    answer = json.loads(answer_str)                                     # 把content中的字符串转成字典
    print("情绪：",answer["emotion"],"|强烈程度：",answer["score"])
    messages.append({"role":"assistant","content":answer_str})