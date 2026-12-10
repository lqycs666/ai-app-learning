import requests
import math
zhipu_key = "你的智谱key"
url = "https://open.bigmodel.cn/api/paas/v4/embeddings"

headers = {
    "Authorization":f"Bearer {zhipu_key}",
    "Content-Type":"application/json"
}

def get_embedding(text):
    data = {"model":"embedding-3","input":text}         # input = 缁?embedding 鏈嶅姟"瑕佽浆鎴愭暟瀛楃殑鏂囧瓧"锛?
                                                        # messages = 缁?chat 鏈嶅姟"涓€涓插璇?銆?
    resp = requests.post(url,headers=headers,json=data)
    result = resp.json()
    return result["data"][0]["embedding"]
def cosine(a,b):            # 绠楀嚭鐨勫悜閲忓氨鏄┖闂翠腑鍧愭爣鐨勭偣锛屾槸2048缁寸┖闂翠腑鐨勭偣锛岄棶棰樺氨鏄繖涓潗鏍囦腑鐨勬煇涓€澶勶紝绠楀嚭鏉ヨ皝绂荤殑杩戣皝灏卞拰闂鐨勫惈涔夊樊涓嶅
    dot = sum(x*y for x,y in zip(a,b))       # q_vec 鍜?get_embedding(chunk)鏄袱涓嫢鏈?048涓暟瀛楀厓绱犵殑鍒楄〃
                                             # 璁╀粬浠繘琛岄厤瀵瑰彉鎴愯凯浠ｅ櫒锛屼緥锛歭ist(zip[1,2,3],[4,5,6])锛岄厤鍑烘潵灏辨槸[(1,4),(2,5),(3,6)]銆?
                                             # 鏀惧湪杩欐鐨勪唬鐮佷腑锛宖or x,y in zip(a,b)鍙栧嚭zip鍒楄〃涓殑绗竴涓厓绱狅紙1锛?锛夎祴鍊肩粰x锛寉杩涘叆寰幆锛?
                                             # 鑰屽墠闈㈢殑x*y灏辩浉褰撲簬寰幆鍐呴儴鐨勭浉涔橈紝澶栭潰鐨剆um鏂规硶灏辨槸绱姞锛岃涔樼Н鐩稿姞銆傛渶缁堝緱鍒颁竴涓拰
    na = math.sqrt(sum(x*x for x in a))      # 杩欎釜鍜屼笂闈㈢殑宸笉澶氾紝鍙槸鏈€鍚庡浜嗕竴姝ュ紑鏍瑰彿锛屾槸鏁板鏂规硶锛岀敤鏉ヨ绠楀悜閲忛暱搴?
    nb = math.sqrt(sum(y*y for y in b))
    return dot/(na*nb)
chunks = ["涓昏鍙細鏉庢旦","濂充富鍙細鏋楅洩","椤圭洰鍚嶇О鍙細銆婃帉蹇冪殑璺濈銆?,"濂充簩鍙?鍒濋洩"]
qustion = "濂充富鍙細鏋楅洩"
q_vec = get_embedding(qustion)

for chunk in chunks:
    score = cosine(q_vec,get_embedding(chunk))    # q_vec鏄棶棰樼殑2048缁村悜閲忥紝get_embedding(chunk)鏄祫鏂欑殑2048缁村悜閲?
    print(f"{score:.4f} {chunk}")
print(list(zip([1,2,3],[4,5,6])))




# dot = sum(x*y for x,y in zip(a,b)) = 
# for x,y in zip(a,b):
#     dot+ = x*y
