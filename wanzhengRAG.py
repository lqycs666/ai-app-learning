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

chunks = ["涓昏鍙潕娴╋紝鎬ф牸鍐呮暃銆?,
    "濂充富鍙灄闆紝鎬ф牸娓╂煍銆?,
    "鏉庢旦鍦ㄧ敾闈㈠乏渚э紝鏋楅洩鍦ㄧ敾闈㈠彸渚с€?,
    "閰嶈锛氬垵闆?,
    "杩欓儴婕墽姣忎釜闀滃ご 8 绉掋€?]

chunk_vect = []
for chunk in chunks:
    vec = get_embedding(chunk)          # 璁＄畻璧勬枡鍧楃殑鍚戦噺
    chunk_vect.append((chunk,vec))      # 鍚戦噺涓庤祫鏂欏潡浠ュ厓缁勭殑鏂瑰紡鏀惧湪涓€璧峰苟瀛樺叆鍒楄〃

while True:
    
    question = input("璇疯緭鍏ラ棶棰橈細")
    if question == "閫€鍑? or question =="缁撴潫":
        break
    q_vec = get_embedding(question)


    scored = []
    for chunk,vec in chunk_vect:
        score = cosine(q_vec,vec)    # 绠楅棶棰樹笌璧勬枡鍧楃殑鐩镐技搴?
        scored.append((chunk,score)) # 灏嗚祫鏂欏潡涓庣浉浼煎害鐨勫厓缁勫苟瀛樺叆鍒楄〃
    scored.sort(key=lambda x:x[1],reverse=True)     # .sort()鍒楄〃鎺掑簭锛屼笉鐢熸垚鏂板垪琛ㄣ€傞粯璁ゅ崌搴忥紝reverse=True闄嶅簭
                                                # lambda x:x[1]琛ㄧず鎸夊厓缁勪腑绗簩涓厓绱犳帓搴?
                                                # 璇硶: 鍑芥暟鍚?= lambda 褰㈠弬 : 杩斿洖鍊?
                                                # lambda鏄畾涔夊尶鍚嶅嚱鏁扮殑鍏抽敭瀛?鐩稿綋浜庡嚱鏁扮殑def
                                                # key 鏄?sort 鐨勪竴涓弬鏁帮紝瀹冪殑浣滅敤鏄?鍛婅瘔 sort锛氱敤杩欎釜鍑芥暟鐨勮繑鍥炲€兼潵缁欐瘡涓厓绱犵畻鍑烘瘮杈冨€?
                                                # x = 鍒楄〃閲岀殑姣忎竴涓厓绱狅紙姣斿 ("濂充富鍙灄闆?, 0.69)锛?
                                                # x[1] = 鍙栨瘡涓厓绱犵殑绗?1 椤癸紙绱㈠紩浠?0 寮€濮嬶紝鎵€浠?x[1] 鏄垎鏁帮級
    top = scored[:2]        # 鍙栧嚭鐩镐技搴﹀墠2鐨勫厓绱?
    print("===妫€绱㈢粨鏋?==")


    for chunk,score in top:        # 灏嗚祫鏂欏潡涓庣浉浼煎害鍒嗗紑锛屽苟鎵撳嵃
        print(f"{score:.4f} {chunk}")
    context = "\n".join(chunk for chunk,score in top)   # 灏嗗墠2涓绱㈢粨鏋滃悎骞舵垚涓€娈垫枃瀛?
    messages = [
    {"role":"system","content":"浣犲彧鏍规嵁璧勬枡鍥炵瓟闂锛岃祫鏂欓噷娌℃湁灏辫涓嶇煡閬撱€?},
    {"role":"user","content":f"璧勬枡:\n{context}\n\n闂:{question}"}
    ]
    data = {"model":"deepseek-chat","messages":messages}
    resp = requests.post(chat_url,headers=chat_headers,json=data)
    result = resp.json()
    print("===鍥炵瓟===")
    print(result["choices"][0]["message"]["content"])





# scored.sort(key=lambda x:x[1],reverse=True)   绛変环浜庯細
#      def get_score(x):       lambda鍖垮悕鍑芥暟鍙樺嚱鏁?
#          return x[1]         鍥犱负x鏄竴涓厓缁勶紝鍙栧嚭鍏冪粍涓殑绗簩涓厓绱犮€倄灏辨槸scored鍒楄〃锛宻cored涓槸鍏冪粍
#      scored.sort(key=get_score,reverse=True)     鍦ㄤ娇鐢?sort鏃讹紝杩欎釜鏂规硶灏卞凡缁忔妸scored涓殑鍙傛暟浼犺繘浜嗗嚱鏁癵et_score
                                                   #  涔熷氨绛変簬 get_score(scored)
                                                   # key 鏄?sort 鐨勪竴涓弬鏁帮紝瀹冪殑浣滅敤鏄?鍛婅瘔 sort锛氱敤杩欎釜鍑芥暟鏉ョ粰姣忎釜鍏冪礌绠楀嚭姣旇緝鍊?
