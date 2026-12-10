def count_chars(s): #方法 count_chars  s是参数
    result = {}    # result的作用是存储结果  这是一个变量名，并不是关键字 result是字典 字典{键 : 值}
    for ch in s:                # ch是字符串s中的每一个字符   for in 的作用是遍历字符串s  ch是临时变量，存储着一次循环的变量
        if ch in result:        # 判断ch是否在result中
            result[ch] = result[ch] + 1   # []在这里是索引，索引是字符串中的每一个字符，result[ch]是字典中ch的值，result[ch] + 1
                                         #  是字典中ch的值加1
        else:
            result[ch] = 1               # 键被写入result，当没有键时python会主动帮你写入键值
    return result
d = count_chars("hello")  # 调用方法，把方法返回的结果赋值给变量d  也就是将字典result赋值给了d
for k ,v in d.items():    # items()方法返回一个包含字典所有键值对的列表，列表中的每个元素都是一个元组，元组的第一个元素是键，第二个元素是值
    print(f"{k}:{v}")
out = ""
for k, v in d.items():
    out = out + k * v        # k*v是将字符k重复v次    h*1 h重复一次赋值给out  

print(out)     
print(d.items())   
