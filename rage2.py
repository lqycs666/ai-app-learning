import requests

api_key = "你的deepseek key"

url = "https://api.deepseek.com/chat/completions"

headers = {
    "Authorization":f"Bearer {api_key}",      # Bearer 鍚庨潰鏄┖鏍硷紝鐒跺悗鏄痑pi,濡傛灉涓嶅姞绌烘牸灏变細杩炲湪涓€璧峰洜涓哄墠闈㈡湁f锛屽瓧绗︿覆杩炴帴
    "Content-Type":"application/json"
}
chunks = ["濂充富鍙細鏋楅洩锛屾€ф牸娓╂煍" ,
"鐢蜂富鍙潕娴╋紝鎬ф牸鍐呮暃" ,
"濂充簩鍙垵闆紝鎬ф牸娓╂煍",
"椤圭洰鍚嶅彨銆婃帉蹇冪殑璺濈銆? ,
"杩欓儴婕墽姣忎釜闀滃ご8绉?]

def search(question,chunks):
    hits = []
    for chunk in chunks:
        for i in range(len(question)-1):    # range(1)鏄粠0寮€濮嬪惊鐜?娆★紝涓嶆槸浠?寮€濮嬨€俽ange鏄敓鎴愪竴涓叉暣鏁帮紝濡傛灉娌℃湁range閭ｄ箞灏卞彧鏈変竴涓暟锛?灏辨槸4娌℃湁鍓嶉潰鐨?23
                                            # 闂鏄瓧绗︿覆range(len(question))鏄瓧绗︿覆鐨勯暱搴?-1鏄洜涓鸿鍙栧埌鍊掓暟绗簩涓紝鍒囩墖鍖呭墠涓嶅寘鍚?
            if question[i:i+2] in chunk:    # 瀵瑰瓧绗︿覆杩涜鍒囩墖锛岀涓€娆″惊鐜槸[0:2]锛屽彇鍒扮殑鏄痆0:2)锛屽搴旀槸鍚﹀湪chunk涓?
                hits.append(chunk)
                break
    return hits
question = "濂充富锛岀敺涓?
relevant = search(question,chunks)
context = "\n".join(relevant)     # "\n".join(relevant)鏄皢妫€绱㈠埌鐨勭浉鍏冲潡鐢ㄦ崲琛岀杩炴帴璧锋潵銆?,".join灏辨槸鐢?,"鏉ヨ繛鎺ュ瓧绗︿覆
                                  # 涓轰粈涔堟嫾鎺ワ細鍥犱负鍑芥暟杩斿洖鐨勬槸鍒楄〃锛屽垪琛ㄥ苟涓嶆柟渚挎ā鍨嬮槄璇伙紝杞垚瀛楃涓茶繃鍚庡氨浼氬緢鏄庝簡锛屾柟渚块槄璇?
print("鎷兼帴鍚庣殑璧勬枡锛歕n", context)
messages = [
        {"role": "system","content":"浣犲彧闇€瑕佹牴鎹祫鏂欏洖绛旈棶棰橈紝璧勬枡涓病鏈夊氨璇翠笉鐭ラ亾"},
        {"role":"user","content":f"璧勬枡鏄痋n{context}\n\n闂锛歿question}" }      # 涓轰粈涔堟槸context:鍥犱负鍒嗗潡锛岀簿鍑嗘绱㈠彧鍙栨湁鏈夌敤鐨勪俊鎭?
                                                                              # 鍑芥暟鎻愬墠鍒嗘竻妤氫簡闇€瑕佹绱㈢殑淇℃伅锛屽彧闇€瑕佹妸闇€瑕佺殑缁欐ā鍨嬪氨鍙互浜?
                                                                              # 杩欐牱閫熷害鏇村揩锛屽氨鍍忔垜闂產i涓€鏍凤紝褰揳i闇€瑕佹煡鎵捐祫鏂欐椂瀹冩绱㈠埌瀵瑰簲淇℃伅鍚庡氨鑳藉洖澶?
                                                                              # 涓嶉渶瑕佸幓闃呰鎵€鏈夌殑璧勬枡                                                                  
]

data = {"model":"deepseek-chat","messages":messages}
resp = requests.post(url,headers=headers,json=data)
result = resp.json()
print("鍥炵瓟锛?,result["choices"][0]["message"]["content"])
