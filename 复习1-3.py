def count_chars(s): #鏂规硶 count_chars  s鏄弬鏁?
    result = {}    # result鐨勪綔鐢ㄦ槸瀛樺偍缁撴灉  杩欐槸涓€涓彉閲忓悕锛屽苟涓嶆槸鍏抽敭瀛?result鏄瓧鍏?瀛楀吀{閿?: 鍊紏
    for ch in s:                # ch鏄瓧绗︿覆s涓殑姣忎竴涓瓧绗?  for in 鐨勪綔鐢ㄦ槸閬嶅巻瀛楃涓瞫  ch鏄复鏃跺彉閲忥紝瀛樺偍鐫€涓€娆″惊鐜殑鍙橀噺
        if ch in result:        # 鍒ゆ柇ch鏄惁鍦╮esult涓?
            result[ch] = result[ch] + 1   # []鍦ㄨ繖閲屾槸绱㈠紩锛岀储寮曟槸瀛楃涓蹭腑鐨勬瘡涓€涓瓧绗︼紝result[ch]鏄瓧鍏镐腑ch鐨勫€硷紝result[ch] + 1
                                         #  鏄瓧鍏镐腑ch鐨勫€煎姞1
        else:
            result[ch] = 1               # 閿鍐欏叆result锛屽綋娌℃湁閿椂python浼氫富鍔ㄥ府浣犲啓鍏ラ敭鍊?
    return result
d = count_chars("hello")  # 璋冪敤鏂规硶锛屾妸鏂规硶杩斿洖鐨勭粨鏋滆祴鍊肩粰鍙橀噺d  涔熷氨鏄皢瀛楀吀result璧嬪€肩粰浜哾
for k ,v in d.items():    # items()鏂规硶杩斿洖涓€涓寘鍚瓧鍏告墍鏈夐敭鍊煎鐨勫垪琛紝鍒楄〃涓殑姣忎釜鍏冪礌閮芥槸涓€涓厓缁勶紝鍏冪粍鐨勭涓€涓厓绱犳槸閿紝绗簩涓厓绱犳槸鍊?
    print(f"{k}:{v}")
out = ""
for k, v in d.items():
    out = out + k * v        # k*v鏄皢瀛楃k閲嶅v娆?   h*1 h閲嶅涓€娆¤祴鍊肩粰out  

print(out)     
print(d.items())   

