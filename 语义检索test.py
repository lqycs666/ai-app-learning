import requests
zhipu_key = "你的智谱key"
url = "https://open.bigmodel.cn/api/paas/v4/embeddings"

headers = {
    "Authorization":f"Bearer {zhipu_key}",
    "Content-Type": "application/json"
}

data = {"model":"embedding-3","input":"女主叫林初雪"}
resp = requests.post(url,headers=headers,json=data)
result = resp.json()
vec = result["data"][0]["embedding"]
print("向量长度：",len(vec))
print("前五个数：",vec[:5])