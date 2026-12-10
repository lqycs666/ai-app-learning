import requests   # request 涓撻棬鍙戦€乭ttp璇锋眰鐨勫簱
                  # 璋?API 鐨?涓変欢濂?鏄粈涔堬紵鍚勮嚜璐熻矗浠€涔堬紵
                  # 1. url  鎺ュ彛鍦板潃 2. headers 璇锋眰澶?3. data 璇锋眰浣?

api_key = "你的deepseek key"   # apikey

url = "https://api.deepseek.com/chat/completions"   # 鎺ュ彛鍦板潃锛宒eepseek浜戠鏈嶅姟鍣ㄧ殑鍦板潃
headers = {   # 闅忕敤鎴烽棶棰樹竴鍚屽彂閫佺粰妯″瀷鐨勪俊鎭紝鍛婅瘔鏈嶅姟鍣紝杩欎釜璇锋眰鏄敱鍝釜鐢ㄦ埛鍙戝嚭鐨勶紝鍙戦€佺殑鏁版嵁绫诲瀷
    "Authorization": f"Bearer {api_key}",    # 浣滅敤鏄憡璇夋湇鍔″櫒锛岃繖涓姹傛槸鐢卞摢涓敤鎴峰彂鍑虹殑
    "Content-Type": "application/json"       # 浣滅敤鏄憡璇夋湇鍔″櫒锛屽彂閫佺殑鏁版嵁绫诲瀷   application/json 琛ㄧず鍙戦€佺殑鏄痡son鏍煎紡鐨勬暟鎹?
                                            # application琛ㄧず搴旂敤鏁版嵁锛宩son琛ㄧずjson鏍煎紡鐨勬暟鎹€?json灏辨槸搴旂敤鏁版嵁鐨勭被鍨?
                                            # Content-Type  灏辨槸涓€涓牸寮忥紝鏍煎紡灏辨槸 鈥滃ぇ绫?鍏蜂綋鏍煎紡鈥濓紝姣斿鍥剧墖鏍煎紡鏄痠mage/png
}
massages = []   # 鑱婂ぉ璁板綍锛屼篃灏辨槸涓婁笅鏂囪蹇嗭紝鐢ㄦ潵淇濆瓨鐢ㄦ埛鍜孉I鐨勫璇濊褰? 鍒楄〃锛屽垪琛ㄤ腑鐨勬暟鎹槸瀛楀吀
while True:
    user = input("杈撳叆闂")
    if user == "閫€鍑?:
        break
    massages.append({"role": "user", "content": user})     # 璇存槑鏄皝璇寸殑鈥渞ole鈥濓細鈥渦ser鈥濊〃绀虹敤鎴凤紙鍥哄畾鏍煎紡锛夊憡璇夋ā鍨嬫槸璋佸湪鎻愰棶棰?
                                                           # 鈥渃ontent鈥濊〃绀哄唴瀹癸紝涔熷氨鏄敤鎴疯緭鍏ョ殑鍐呭

    data = {
    "model": "deepseek-chat","messages":massages             # 鎸囧畾妯″瀷鍥炵瓟锛宮essages鏄亰澶╄褰曘€傝繖閲屾槸澶嶆暟messages浠ｈ〃澶氭潯锛屽畠鏄垪琛?
                                                             # massages鍦ㄧ涓€娆′腑灏辨槸鐢ㄦ埛杈撳叆鐨勯棶棰?
}
    resp = requests.post(url, headers=headers, json=data)    # 鍙戦€佽姹?璋冪敤request搴撴柟娉昿ost 鍙戦€佽姹傦紝url鏄帴鍙ｅ湴鍧€锛?
                                                             # headers鏄姹傚ご锛宒ata鏄彂閫佺殑鏁版嵁
                                                             # post锛坲rl锛?url鏄繀瑕佸弬鏁?
                                                             # 鍚庣画鐨勫彲浠ョ敤request涓殑鍏抽敭瀛椾笉鐢ㄥ湪涔庨『搴忋€備緥濡俲son=data
    result = resp.json()                                     # resp.json() 灏嗚繑鍥炵殑json鏍煎紡鐨勬暟鎹浆鍖栦负python涓殑瀛楀吀
                                                             # json()鏂规硶鐨勪綔鐢ㄥ氨鏄浆鍖栦负瀛楀吀锛屼笉杩囨槸json鏍煎紡鐨?
    answer = result["choices"][0]["message"]["content"]      # 鍦ㄨ繑鍥炵殑鏁版嵁涓彇鍑?choices"閿殑鍊硷紝"choices"鐨勫€兼槸涓€涓垪琛?
                                                             # choices[0]鍙栧嚭鍒楄〃鐨勭涓€涓厓绱狅紝鏄竴涓瓧鍏?
                                                             # 鍐嶅彇鍑?content"閿殑鍊硷紝涔熷氨鏄湰娆＄殑鍥炵瓟
                                                             # 杩欓噷鏄痬essage鏄崟鏁帮紝涔熷氨鏄竴鏉★紝鍥犱负鍥炵瓟鐨勫瓧鍏稿氨涓€涓俊鎭?
    answers = result["id"] 
    print("AI",answer,"鏈璇锋眰鐨勭紪鍙锋槸锛?,answers)                                       # 杈撳嚭鍥炵瓟
    massages.append({"role":"assistant","content":answer})   # "role":"assistant"琛ㄧずai鐨勮韩浠斤紝灏哸i鐨勫洖绛斿啓鍏ュ垪琛╩assages涓?




# 浠ヤ笅鏄姹傝繑鍥炵殑鏁版嵁鏈夐偅浜涗笢瑗匡紝闇€瑕佸彇浠€涔堜笢瑗?

#     result = {
#     "id": "chatcmpl-xxx",          # 杩欐璇锋眰鐨勭紪鍙?
#     "object": "chat.completion",
#     "created": 1764558900,         # 鏃堕棿鎴?
#     "model": "deepseek-chat",      # 鐢ㄤ簡鍝釜妯″瀷
#     "choices": [                   # 鈫?杩欏氨鏄綘闂殑 choices
#         {
#             "index": 0,            # 绗嚑鏉″€欓€?
#             "message": {           # 杩欐潯鍊欓€夌殑鍐呭
#                 "role": "assistant",
#                 "content": "鎴戞槸DeepSeek..."
#             },
#             "finish_reason": "stop"  # 涓轰粈涔堝仠锛坰top=姝ｅ父璇村畬锛?
#         }
#     ],
#     "usage": {                     # 鐢ㄩ噺锛堣姳浜嗗灏?token锛?
#         "prompt_tokens": 10,
#         "completion_tokens": 8,
#         "total_tokens": 18
#     }
# }
