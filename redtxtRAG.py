import requests
import math

zhipu_key = "你的智谱key"
url = "https://open.bigmodel.cn/api/paas/v4/embeddings"

# "r" —— 只读模式（read）   with用完自动关闭文件（标准写法，不用手动 f.close()）
try:
    with open("资料.txt","r",encoding="utf-8") as f:    # 阅读资料文件，open("资料.txt", "r", encoding="utf-8") —— 打开文件
                                                    # utf-8编码格式，可以读取中文。as f —— 把文件对象赋值给变量f
        text = f.read()                             # 所有内容读成一个字符串
    chunks = []                                     # split() 永远返回一个列表，列表里的每个元素是字符串（切出来的每一段）
    for para in text.split("\n\n"):                 # text.split("\n\n") —— 把字符串按两个换行符分割成多个段落（文件里两个资料间有两个换行）
        para = para.strip()                         # para.strip() —— 去掉首尾的空白字符。例如： 
                                                    # "  hello  ".strip()      # → "hello"去掉两边所有空格   "he llo".strip()         # → "he llo"中间的没动！
        if para:
            chunks.append(para)
       
except FileNotFoundError:
    print("未找到文件")
    exit()
except Exception as e:
    print(f"读取文件时出错: {e}")
    print("可能是网络或者key错误")
    exit()
headers = {
    "Authorization":f"Bearer {zhipu_key}",
    "Content-Type":"application/json"
}

def get_embedding(text):
    data = {"model":"embedding-3","input":text}
    resp = requests.post(url,headers=headers,json=data)
    result = resp.json()
    return result["data"][0]["embedding"]

def cosine(a,b):
    dot = sum(x*y for x,y in zip(a,b))
    na = math.sqrt(sum(x*x for x in a))
    nb = math.sqrt(sum(y*y for y in b))
    return dot/(na*nb)
    
deepseek_key = "你的deepseek key"
chat_url = "https://api.deepseek.com/chat/completions"
chat_headers = {
    "Authorization":f"Bearer {deepseek_key}",
    "Content-Type":"application/json"
}
chunk_vect = []
for chunk in chunks:
    vec = get_embedding(chunk)
    chunk_vect.append((chunk,vec))
while True:
    question = input("请输入问题:")
    if question == "退出" or question == "结束":
        break
    try:
      q_vec = get_embedding(question)
      scored=[]
      for chunk,vec in chunk_vect:
        score = cosine(q_vec,vec)
        scored.append((chunk,score))
        scored.sort(key= lambda x:x[1],reverse=True)
      top=scored[:2]
      print("===检索结果===")
      for chunk,score in top:
        print(f"{chunk} {score:.4f}")
        context ="\n".join(chunk for chunk,score in top)    # 把相关资料块用换行符连接起来
      messages = [
              {"role":"system","content":"你只需要根据资料回答问题，资料中没有就说不知道"},
              {"role":"user","content":f"资料是:\n{context}\n\n问题是:{question}"}
      ]
      data = {"model":"deepseek-chat","messages":messages}
      resp = requests.post(chat_url,headers=chat_headers,json=data)
      result = resp.json()
      print("===回答===")
      print(result["choices"][0]["message"]["content"])  
    except Exception as e:
        print("这次请求失败了：", e)
        print("请重试，或检查网络 / key / 余额")
        continue   
    