import requests

api_key = "你的deepseek key"
url = "https://api.deepseek.com/chat/completions"
headers ={
    "Authorization":f"Bearer {api_key}",
    "Content-Type":"application/json"
}
messages = [
    {
        "role":"system","content":"浣犳槸涓€涓儏鎰熷垽鏂姪鎵嬶紝鐢ㄦ埛浼氬彂鏉ヤ竴鍙ヨ瘽锛屼綘鍙洖绛斾竴涓瘝锛氬紑蹇?闅捐繃/鐢熸皵/骞抽潤锛屼笉瑕佸璇磋瘽銆?
    }                                                       # system鏄郴缁熸彁绀猴紝cotent鏄唴瀹癸紝灏辨槸n棰勮鐨勫唴瀹癸紝鍜宻kill宸笉澶?
                                                            # system灏辨槸瑙掕壊璁惧畾
]
while True:
    user = input("璇村嚭浣犵殑鎯呯华")
    if user == "閫€鍑?:
        break
    messages.append({
        "role":"user","content":user
    })
    data={"model":"deepseek-chat","messages":messages}
    resp = requests.post(url,headers=headers,json=data)
    result = resp.json()
    ansuer = result["choices"][0]["message"]["content"]
    print("鎯呯华:",ansuer)
    messages.append({
        "role":"assistant","content":ansuer
    })
