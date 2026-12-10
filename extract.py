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
        "role":"system","content":"浣犳槸涓€涓俊鎭彁鍙栧姪鎵嬨€傜敤鎴蜂細鍙戞潵涓€娈垫枃瀛楋紝浣犱粠涓彁鍙栦俊鎭紝鍙緭鍑轰竴涓?
        "JSON 瀵硅薄锛屾牸寮忎负锛歿\"宀椾綅\": \"...\", \"鎶€鑳借姹俓": [\"...\", \"...\"], \"钖祫\": \"...\"}銆?
        "娌℃彁鍒扮殑瀛楁灏卞～ null銆備笉瑕佽緭鍑?JSON 浠ュ鐨勪换浣曞唴瀹广€?
    }
]
text =  "鎷涜仒 AI 搴旂敤寮€鍙戝伐绋嬪笀锛岃姹傜啛鎮?Python銆丷AG 鍜?FastAPI锛屾湁鏁版嵁搴撶粡楠屼紭鍏堬紝钖祫 15-25K銆?
messages.append({
    "role":"user","content":text
})
data = {"model":"deepseek-chat","messages":messages}
resp=requests.post(url,headers=headers,json=data)
result = resp.json()
answer_str = result["choices"][0]["message"]["content"]
answer = json.load(answer_str)
print("宀椾綅锛?,answer["宀椾綅"])
print("鎶€鑳借姹傦細",answer["鎶€鑳借姹?])
print("钖祫锛?,answer["钖祫"])
