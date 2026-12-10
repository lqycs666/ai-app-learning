import requests

api_key = "你的deepseek key"

url = "https://api.deepseek.com/chat/completions"

headers = {
    "Authorization":f"Bearer {api_key}",      # Bearer 后面是空格，然后是api,如果不加空格就会连在一起因为前面有f，字符串连接
    "Content-Type":"application/json"
}
chunks = ["女主叫：林雪，性格温柔" ,
"男主叫李浩，性格内敛" ,
"女二叫初雪，性格温柔",
"项目名叫《掌心的距离》" ,
"这部漫剧每个镜头8秒"]

def search(question,chunks):
    hits = []
    for chunk in chunks:
        for i in range(len(question)-1):    # range(1)是从0开始循环1次，不是从1开始。range是生成一串整数，如果没有range那么就只有一个数，4就是4没有前面的123
                                            # 问题是字符串range(len(question))是字符串的长度,-1是因为要取到倒数第二个，切片包前不包后
            if question[i:i+2] in chunk:    # 对字符串进行切片，第一次循环是[0:2]，取到的是[0:2)，对应是否在chunk中
                hits.append(chunk)
                break
    return hits
question = "女主，男主"
relevant = search(question,chunks)
context = "\n".join(relevant)     # "\n".join(relevant)是将检索到的相关块用换行符连接起来。",".join就是用","来连接字符串
                                  # 为什么拼接：因为函数返回的是列表，列表并不方便模型阅读，转成字符串过后就会很明了，方便阅读
print("拼接后的资料：\n", context)
messages = [
        {"role": "system","content":"你只需要根据资料回答问题，资料中没有就说不知道"},
        {"role":"user","content":f"资料是\n{context}\n\n问题：{question}" }      # 为什么是context:因为分块，精准检索只取有有用的信息
                                                                              # 函数提前分清楚了需要检索的信息，只需要把需要的给模型就可以了
                                                                              # 这样速度更快，就像我问ai一样，当ai需要查找资料时它检索到对应信息后就能回复
                                                                              # 不需要去阅读所有的资料                                                                  
]

data = {"model":"deepseek-chat","messages":messages}
resp = requests.post(url,headers=headers,json=data)
result = resp.json()
print("回答：",result["choices"][0]["message"]["content"])