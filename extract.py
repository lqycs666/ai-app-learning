import requests
import json
api_key = "你的deepseek key"
url = "https://api.deepseek.com/chat/completions"
headers = {
    "Authorization": f"Bearer{api_key}",
    "Content-Type":"application/json"
}
messages = [
    {
        "role":"system","content":"你是一个信息提取助手。用户会发来一段文字，你从中提取信息，只输出一个"
        "JSON 对象，格式为：{\"岗位\": \"...\", \"技能要求\": [\"...\", \"...\"], \"薪资\": \"...\"}。"
        "没提到的字段就填 null。不要输出 JSON 以外的任何内容。"
    }
]
text =  "招聘 AI 应用开发工程师，要求熟悉 Python、RAG 和 FastAPI，有数据库经验优先，薪资 15-25K。"
messages.append({
    "role":"user","content":text
})
data = {"model":"deepseek-chat","messages":messages}
resp=requests.post(url,headers=headers,json=data)
result = resp.json()
answer_str = result["choices"][0]["message"]["content"]
answer = json.load(answer_str)
print("岗位：",answer["岗位"])
print("技能要求：",answer["技能要求"])
print("薪资：",answer["薪资"])