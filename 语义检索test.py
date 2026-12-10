import requests
zhipu_key = "你的智谱key"
url = "https://open.bigmodel.cn/api/paas/v4/embeddings"

headers = {
    "Authorization":f"Bearer {zhipu_key}",
    "Content-Type": "application/json"
}

data = {"model":"embedding-3","input":"濂充富鍙灄鍒濋洩"}
resp = requests.post(url,headers=headers,json=data)
result = resp.json()
vec = result["data"][0]["embedding"]
print("鍚戦噺闀垮害锛?,len(vec))
print("鍓嶄簲涓暟锛?,vec[:5])
