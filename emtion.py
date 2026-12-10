import requests

api_key = "你的deepseek key"
url = "https://api.deepseek.com/chat/completions"
headers ={
    "Authorization":f"Bearer {api_key}",
    "Content-Type":"application/json"
}
messages = [
    {
        "role":"system","content":"你是一个情感判断助手，用户会发来一句话，你只回答一个词：开心/难过/生气/平静，不要多说话。"
    }                                                       # system是系统提示，cotent是内容，就是n预设的内容，和skill差不多
                                                            # system就是角色设定
]
while True:
    user = input("说出你的情绪")
    if user == "退出":
        break
    messages.append({
        "role":"user","content":user
    })
    data={"model":"deepseek-chat","messages":messages}
    resp = requests.post(url,headers=headers,json=data)
    result = resp.json()
    ansuer = result["choices"][0]["message"]["content"]
    print("情绪:",ansuer)
    messages.append({
        "role":"assistant","content":ansuer
    })