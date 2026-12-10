import requests
                                                        # RAG灏辨槸妫€绱?澧炲己+鐢熸垚
                                                        # "澧炲己"锛圓ugmented锛夌殑鎰忔€濆氨鏄細妯″瀷鑷繁鐨勮蹇嗕笉澶燂紝鐢ㄥ閮ㄨ祫鏂欑粰瀹冨姞鏂?
api_key = "你的deepseek key"
url = "https://api.deepseek.com/chat/completions"
headers = {
    "Authorization":f"Bearer {api_key}",      # Bearer 鍚庨潰鏄┖鏍硷紝鐒跺悗鏄痑pi,濡傛灉涓嶅姞绌烘牸灏变細杩炲湪涓€璧峰洜涓哄墠闈㈡湁f锛屽瓧绗︿覆杩炴帴
    "Content-Type":"application/json"
}
knowledge="""
銆婃帉蹇冮」鐩€嬭瀹氾細
-涓昏鍙細鏉庢旦锛屾€ф牸鍐呮暃
-濂充富鍙細鏋楅洩锛屾€ф牸娓╂煍
-鏉庢旦鍦ㄧ敾闈㈠乏渚э紝鏋楅洩鍦ㄧ敾闈㈠彸渚?
"""                                           # 涓夊紩鍙峰氨鏄法琛屽啓瀛楃涓诧紝鍙屽紩鍙锋瘡娆℃崲琛岄兘浼氱敓鎴愭柊鐨勫弻寮曞彿锛屼笁寮曞彿鏇村姞鏂逛究
messages =[{
    "role":"system","content":"浣犲彧鏍规嵁鐢ㄦ埛鎻愪緵鐨勮祫鏂欏洖绛旈棶棰樸€傝祫鏂欓噷娌℃湁浣犲氨鍥炵瓟:'璧勬枡涓病鏈夋壘鍒?,涓嶈缂栭€犮€?,
    "role":"user","content":f"杩欐槸鎻愪緵鐨勮祫鏂橽n{knowledge}銆?}     # f 鐨勪綔鐢細璁╄繖涓瓧绗︿覆鍙樻垚 f-string锛堟牸寮忓寲瀛楃涓诧級鍔犱簡fnowledge灏辨槸鍙橀噺
                                                                 # 娌℃湁f nowledge灏辨槸nowledge杩欏嚑涓瓧姣?
    ]
while True:
    user = input("璇疯緭鍏ラ棶棰?)
    if user == "閫€鍑?:
        break
    messages.append({"role":"user","content":user})
    data = {"model":"deepseek-chat","messages":messages}
    resp = requests.post(url,headers=headers,json=data)
    result= resp.json()
    answer = result["choices"][0]["message"]["content"]
    messages.append({"role":"assistant","content":answer})
    print(answer)
