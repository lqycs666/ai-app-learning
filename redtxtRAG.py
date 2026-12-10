import requests
import math

zhipu_key = "你的智谱key"
url = "https://open.bigmodel.cn/api/paas/v4/embeddings"

# "r" 鈥斺€?鍙妯″紡锛坮ead锛?  with鐢ㄥ畬鑷姩鍏抽棴鏂囦欢锛堟爣鍑嗗啓娉曪紝涓嶇敤鎵嬪姩 f.close()锛?

with open("璧勬枡.txt","r",encoding="utf-8") as f:    # 闃呰璧勬枡鏂囦欢锛宱pen("璧勬枡.txt", "r", encoding="utf-8") 鈥斺€?鎵撳紑鏂囦欢
                                                    # utf-8缂栫爜鏍煎紡锛屽彲浠ヨ鍙栦腑鏂囥€俛s f 鈥斺€?鎶婃枃浠跺璞¤祴鍊肩粰鍙橀噺f
    text = f.read()                                 # 鎵€鏈夊唴瀹硅鎴愪竴涓瓧绗︿覆
chunks = []                                         # split() 姘歌繙杩斿洖涓€涓垪琛紝鍒楄〃閲岀殑姣忎釜鍏冪礌鏄瓧绗︿覆锛堝垏鍑烘潵鐨勬瘡涓€娈碉級
for para in text.split("\n\n"):                     # text.split("\n\n") 鈥斺€?鎶婂瓧绗︿覆鎸変袱涓崲琛岀鍒嗗壊鎴愬涓钀斤紙鏂囦欢閲屼袱涓祫鏂欓棿鏈変袱涓崲琛岋級
    para = para.strip()                             # para.strip() 鈥斺€?鍘绘帀棣栧熬鐨勭┖鐧藉瓧绗︺€備緥濡傦細 
                                                    # "  hello  ".strip()      # 鈫?"hello"鍘绘帀涓よ竟鎵€鏈夌┖鏍?  "he llo".strip()         # 鈫?"he llo"涓棿鐨勬病鍔紒
    if para:
        chunks.append(para)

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
    question = input("璇疯緭鍏ラ棶棰?")
    q_vec = get_embedding(question)
    scored=[]
    for chunk,vec in chunk_vect:
        score = cosine(q_vec,vec)
        scored.append((chunk,score))
    scored.sort(key= lambda x:x[1],reverse=True)
    top=scored[:2]
    print("===妫€绱㈢粨鏋?==")
    for chunk,score in top:
        print(f"{chunk} {score:.4f}")
    context ="\n".join(chunk for chunk,score in top)    # 鎶婄浉鍏宠祫鏂欏潡鐢ㄦ崲琛岀杩炴帴璧锋潵
    messages = [
        {"role":"system","content":"浣犲彧闇€瑕佹牴鎹祫鏂欏洖绛旈棶棰橈紝璧勬枡涓病鏈夊氨璇翠笉鐭ラ亾"},
        {"role":"user","content":f"璧勬枡鏄?\n{context}\n\n闂鏄?{question}"}
]
    data = {"model":"deepseek-chat","messages":messages}
    resp = requests.post(chat_url,headers=chat_headers,json=data)
    result = resp.json()
    print("===鍥炵瓟===")
    print(result["choices"][0]["message"]["content"])
