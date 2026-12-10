import requests
import math
zhipu_key = "你的智谱key"
url = "https://open.bigmodel.cn/api/paas/v4/embeddings"

headers = {
    "Authorization":f"Bearer {zhipu_key}",
    "Content-Type":"application/json"
}

def get_embedding(text):
    data = {"model":"embedding-3","input":text}         # input = 给 embedding 服务"要转成数字的文字"；
                                                        # messages = 给 chat 服务"一串对话"。
    resp = requests.post(url,headers=headers,json=data)
    result = resp.json()
    return result["data"][0]["embedding"]
def cosine(a,b):            # 算出的向量就是空间中坐标的点，是2048维空间中的点，问题就是这个坐标中的某一处，算出来谁离的近谁就和问题的含义差不多
    dot = sum(x*y for x,y in zip(a,b))       # q_vec 和 get_embedding(chunk)是两个拥有2048个数字元素的列表
                                             # 让他们进行配对变成迭代器，例：list(zip[1,2,3],[4,5,6])，配出来就是[(1,4),(2,5),(3,6)]。
                                             # 放在这次的代码中，for x,y in zip(a,b)取出zip列表中的第一个元素（1，4）赋值给x，y进入循环，
                                             # 而前面的x*y就相当于循环内部的相乘，外面的sum方法就是累加，讲乘积相加。最终得到一个和
    na = math.sqrt(sum(x*x for x in a))      # 这个和上面的差不多，只是最后多了一步开根号，是数学方法，用来计算向量长度
    nb = math.sqrt(sum(y*y for y in b))
    return dot/(na*nb)
chunks = ["主角叫：李浩","女主叫：林雪","项目名称叫：《掌心的距离》","女二叫:初雪"]
qustion = "女主叫：林雪"
q_vec = get_embedding(qustion)

for chunk in chunks:
    score = cosine(q_vec,get_embedding(chunk))    # q_vec是问题的2048维向量，get_embedding(chunk)是资料的2048维向量
    print(f"{score:.4f} {chunk}")
print(list(zip([1,2,3],[4,5,6])))




# dot = sum(x*y for x,y in zip(a,b)) = 
# for x,y in zip(a,b):
#     dot+ = x*y