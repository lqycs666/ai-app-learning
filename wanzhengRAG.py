import requests
import math

zhipu_key = "你的智谱key"
url = "https://open.bigmodel.cn/api/paas/v4/embeddings"
headers = {
    "Authorization":f"Bearer {zhipu_key}",
    "Content-Type":"application/json"
}

def get_embedding(text):
    data = {
        "model": "embedding-3",
        "input": text
    }
    response = requests.post(url, headers=headers, json=data)
    result = response.json()
    return result['data'][0]['embedding']


def cosine(a,b):
    dot = sum(x*y for x,y in zip(a,b))
    na = math.sqrt(sum(x*x for x in a))
    ab = math.sqrt(sum(y*y for y in b))
    return dot / (na * ab)

deepseek_key = "你的deepseek key"
chat_url = "https://api.deepseek.com/chat/completions"

chat_headers = {
    "Authorization":f"Bearer {deepseek_key}",
    "Content-Type":"application/json"
}

chunks = ["主角叫李浩，性格内敛。",
    "女主叫林雪，性格温柔。",
    "李浩在画面左侧，林雪在画面右侧。",
    "配角：初雪",
    "这部漫剧每个镜头 8 秒。"]

chunk_vect = []
for chunk in chunks:
    vec = get_embedding(chunk)          # 计算资料块的向量
    chunk_vect.append((chunk,vec))      # 向量与资料块以元组的方式放在一起并存入列表

while True:
    
    question = input("请输入问题：")
    if question == "退出" or question =="结束":
        break
    q_vec = get_embedding(question)


    scored = []
    for chunk,vec in chunk_vect:
        score = cosine(q_vec,vec)    # 算问题与资料块的相似度
        scored.append((chunk,score)) # 将资料块与相似度的元组并存入列表
    scored.sort(key=lambda x:x[1],reverse=True)     # .sort()列表排序，不生成新列表。默认升序，reverse=True降序
                                                # lambda x:x[1]表示按元组中第二个元素排序
                                                # 语法: 函数名 = lambda 形参 : 返回值
                                                # lambda是定义匿名函数的关键字,相当于函数的def
                                                # key 是 sort 的一个参数，它的作用是"告诉 sort：用这个函数的返回值来给每个元素算出比较值"
                                                # x = 列表里的每一个元素（比如 ("女主叫林雪", 0.69)）
                                                # x[1] = 取每个元素的第 1 项（索引从 0 开始，所以 x[1] 是分数）
    top = scored[:2]        # 取出相似度前2的元素
    print("===检索结果===")


    for chunk,score in top:        # 将资料块与相似度分开，并打印
        print(f"{score:.4f} {chunk}")
    context = "\n".join(chunk for chunk,score in top)   # 将前2个检索结果合并成一段文字
    messages = [
    {"role":"system","content":"你只根据资料回答问题，资料里没有就说不知道。"},
    {"role":"user","content":f"资料:\n{context}\n\n问题:{question}"}
    ]
    data = {"model":"deepseek-chat","messages":messages}
    resp = requests.post(chat_url,headers=chat_headers,json=data)
    result = resp.json()
    print("===回答===")
    print(result["choices"][0]["message"]["content"])





# scored.sort(key=lambda x:x[1],reverse=True)   等价于：
#      def get_score(x):       lambda匿名函数变函数
#          return x[1]         因为x是一个元组，取出元组中的第二个元素。x就是scored列表，scored中是元组
#      scored.sort(key=get_score,reverse=True)     在使用.sort时，这个方法就已经把scored中的参数传进了函数get_score
                                                   #  也就等于 get_score(scored)
                                                   # key 是 sort 的一个参数，它的作用是"告诉 sort：用这个函数来给每个元素算出比较值"