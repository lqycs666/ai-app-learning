import requests
import json
api_key = "你的deepseek key"
url = "https://api.deepseek.com/chat/completions"
headers = {
    "Authorization":f"Bearer {api_key}",
    "Content-Type":"application/json"
}
messages = [{
    "role":"system","content":"浣犳槸涓€涓儏鎰熷垽鏂姪鎵嬨€?
    "鐢ㄦ埛浼氬彂鏉ヤ竴鍙ヨ瘽锛屼綘鍙緭鍑轰竴涓?JSON 瀵硅薄锛屽寘鍚袱涓瓧娈碉細emotion锛堝彇鍊硷細寮€蹇?闅捐繃/鐢熸皵/骞抽潤鍜?
    "score锛?鍒?0鐨勬暣鏁帮級銆備笉瑕佽緭鍑?JSON 浠ュ鐨勪换浣曞唴瀹广€?
}]
while True:
    user = input("璇疯緭鍏ヤ竴鍙ヨ瘽锛?)    #绋嬪簭杩愯鍚庯紝涓嶉€€鍑哄啀娆¤繍琛岀▼搴忥紝浼氳繍琛屽け鏁堬紝鍥犱负vs浼氬湪缁堢鎵ц杩愯鏂囦欢鍦板潃
                                    # 鑰屽惊鐜腑涓€鐩村湪input锛岄噸鏂拌繍琛岀▼搴忚繍琛屾枃浠跺湴鍧€灏变細鎴愪负input鐨勮緭鍏?
    if user == "閫€鍑?:
        break
    messages.append({"role":"user","content":user})
    data = {"model":"deepseek-chat","messages":messages}
    resp = requests.post(url,headers=headers,json=data)
    if resp.status_code != 200:                         # 200琛ㄧず璇锋眰鎴愬姛锛岄潪200琛ㄧず璇锋眰澶辫触锛宺esp.status_code鑾峰彇璇锋眰鐘舵€佺爜
                                                        # 401key澶辨晥 402浣欓涓嶈冻 429璇锋眰棰戠箒 500鏈嶅姟鍣ㄩ敊璇?400璇锋眰鏍煎紡閿欒
        print("璇锋眰澶辫触",resp.status_code)
        print("鏈嶅姟鍣ㄨ锛?,resp.text)                    # resp.text鑾峰彇鏈嶅姟鍣ㄨ繑鍥炵殑瀛楃涓?
        break
    result = resp.json()                            # resp.json()杩斿洖涓€涓瓧鍏革紝涔熷氨鏄痳esult鏄瓧鍏革紝澶栧眰鐨勬暣涓槸瀛楀吀
    answer_str = result["choices"][0]["message"]["content"]             # 鎶婅緭鍑虹殑鍐呭content瀛楃涓茶祴鍊肩粰answer_str
    try:                                                                # try except 璇曡繍琛屼唬鐮侊紝try涓殑浠ｇ爜灏辨槸璇曡繍琛屼唬鐮侊紝
                                                                        # 濡傛灉璇曡繍琛屼唬鐮佹湁閿欒灏辫繍琛宔xcept涓殑
        answer = json.loads(answer_str)                                 # 妫€鏌ユā鍨嬭繑鍥炵殑鍐呭鑳戒笉鑳芥纭В鏋愭垚 JSON"锛堥槻妯″瀷娌℃寜绾﹀畾杈撳嚭)    
        print("鎯呯华锛?,answer["emotion"],"|寮虹儓绋嬪害锛?,answer["score"])
    except Exception as e:                                              # Exception鏄墍鏈夐敊璇殑鐖剁被
                                                                        # 鎹曡幏鎵€鏈夐敊璇紝骞惰捣涓悕瀛?e锛宔鏄彉閲?
        print("瑙ｆ瀽json澶辫触",e)
        print("妯″瀷杩斿洖鐨勬槸锛?,answer_str)
   
    answer = json.loads(answer_str)                                     # 鎶奵ontent涓殑瀛楃涓茶浆鎴愬瓧鍏?
    print("鎯呯华锛?,answer["emotion"],"|寮虹儓绋嬪害锛?,answer["score"])
    messages.append({"role":"assistant","content":answer_str})
