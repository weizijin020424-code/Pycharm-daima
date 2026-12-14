"""
条件判断：if elif else and or
for循环 用来遍历
break 跳出循环
continue 跳出档次循环，继续下一次循环
pass 占位符，什么都不做
while循环
"""
# list1 = (1,2,3,4,5,6)

#     if num > 2 and num < 4:
#         print(num)

# for i in range(2,11):
#     print(i)

# for i in  range(21):
#     if i != 10:
#         print(i)
#     else:
#         continue

# num = 10
# while True:
#     guess = int(input("请输入数字："))
#     if guess == num:
#         break

# # 让用户输入一个年份（用 input() 函数接收，判断它是不是闰年。（提示：能被4整除但不能被100整除，或者能被400整除）
# year = int(input("请输入一个年份："))
# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#     print(f"{year} 是闰年")
# else:
#     print(f"{year} 不是闰年")

# # 要求： 计算 1 到 100 之间所有数字的和（1+2+3+...+100）。用 for 循环实现
# num1 = []
# for i in range(1,100):
#     num1.append(i)
# num2 = sum(num1)
# print(num2)
# num1 = sum(i for i in range(1,101))
# print(num1)

# # 1~100 偶数和 for + sum
# num1 = sum(i for i in range(1,101) if i % 2 ==0)
# print(num1)

# # 找出 1-100 内的所有偶数，放入一个列表里面打印出来
# # 要求： 使用 for 循环和 if 判断，找出 1 到 100 以内的所有偶数
# list1 = []
# for i in range(1, 101):
#     if i % 2 == 0:
#          list1.append(i)
# print(list1)

# # 打印直角三角形（嵌套循环，必考题型！）
# # 要求： 用嵌套循环打印出以下图形：
# # *
# # * *
# # * * *
# # * * * *
# for i in range(1,5):
#     for j in range(0,i):
#         print('*',end=' ')
#     print()
# print('-------------------------------------------')

# # 找最大值
# # 要求： 给定一个列表 nums = [23, 89, 45, 12, 67, 98]，用 for 循环找出里面最大的数字
# nums = [23, 89, 45, 12, 67, 98]
# max_num = 0
# for i in nums:
#     if i > max_num:
#         max_num = i
# print(max_num)

# # 用户输入求和
# # 编写一个程序，让用户不断输入数字，累加求和，当用户输入 0 时结束循环，并输出总和
# num1 = 0
# while True:
#     num2 = int(input("请输入一个数字（输入 0 结束）："))
#     if num2 == 0:
#         break
#     num1 += num2
# print(num1)
#
# for i in range(1,10):
#     for j in  range(1,i+1):
#         print(f"{j}×{i}={j*i}",end='\t')
#     print()


"""
字符串：'' "" """""""
转义符：\n 换行符  \t 制表符  \\ \' \"  r 取消所有转义
基础运算：+拼接  *复制多个  in
字符串下标
常用内置方法：清洗类  strip() 去掉两边的空格  只去掉左边的空格了lstrip（）  只去掉右边的空格rstrip()
统一大小写：统一变成大号 upper() 统一变成小写lower（） 每个单词的首字母变成大写title() 每个单词的首字母大写，其余小写capitalize() 大小写互换”Hello Python“swapcase()
分割和合并：分割 split() str-->list  合并 join list-->str
替换：replace()
查找类：find() 返回找到的第一个索引，找不到返回-1  index() 返回找到的第一个索引，找不到报错   rfind()/rindex() 从右边开始找，找不到返回/报错  count()统计出现次数，找不到返回0
判断类：isdigit()  isalpha()  isalnum()  isupper()  islower()  startswith()  endswith()
"""
# str1 = "12ad - 24"
# print(len(str1))
# print("aa\bb")
# url = r"https:\\sdsaf\newlab.com"
# print(url)

# a = "123"
# b = "abcd"
# c = "***"
# print(a+b+c)
# d = "-"
# print(d*5)
# e = "这是一个赌博网站"
# if "赌博" in e:
#     print("违规")

# a = "这是一个赌博网站"
# print(a[2:7:2])
# num = "17882261537"
# print(num[0:3]+'*'*4+num[-4:])

# str1 = " sdjfkjsdkj "
# str_new = str1.strip()
# print(str_new)
# str1 = " AhjvAUHudds "
# str_new = str1.lstrip()
# print(str_new)

# str1 = "first-class-school-bus"
# list_new = str1.split("-")
# print(list_new)
# str2 = str1.replace("first","second")
# print(str2)
# list1 = ['hello','world','python']
# new_str = "-".join(list1)
# print(new_str)

# str1 = "澳门新葡京，赌博就来"
# sensitive_words = ["暴力", "色情", "赌博"]
# new_str = str1
# for word in sensitive_words:
#     new_str = new_str.replace(word,"**")
# print(new_str)

# sentence = "Python is a powerful language"
# # 要求：
# # 生成新字符串"language powerful a is Python"
# new_sentence = " ".join(sentence.split()[::-1])
# print(new_sentence)

# path = "C:/Users/admin/Documents/report.pdf"
# # 要求：
# # 1. 提取文件名 "report.pdf"
# # 2. 分离出文件名 "report" 和扩展名 "pdf"
# # 3. 合成新的字符串 "report_backup.pdf"
# path1 = path.split('/')[-1]
# print(path1)
# name, ext = path1.rsplit('.', 1)
# print(name,ext)
# new_path = f"{name}_backup.{ext}"
# print(new_path)

# path = "filename.pdf"
# print(path.isdigit())  # 判断字符串是否全部由数字组成
# print(path.isalpha())  # 判断字符串是否全部由字母组成
# print(path.isalnum())  # 判断字符串是否全部由字母+数字组成（不能包含符号）
# print(path.isupper())  # 判断字符串是否全部大写
# print(path.islower())  # 判断字符串是否全部小写
# print(path.startswith("ab"))  # 判断字符串是否以ab开头
# print(path.endswith("pdf"))  # 判断字符串是否以pdf结尾

# text = """Python是一种高级编程语言。
# Python的设计哲学强调代码可读性。
# Python是数据科学中最流行的语言之一。"""
# # 要求：
    # # 1. 统计"Python"出现的次数（不区分大小写）
# # 2. 统计总字符数（不含空格和换行）
# # 3. 统计有多少个句子（以。或.结尾）
# # 4. 找出最长的一行
# print("1.'Python'出现次数:", text.lower().count('python'))
# text1 = text.strip().replace('\n','')
# print("2.总字符数（不含空格和换行）:", text1)
# text2 = text.count('。')+text.count('.')
# print("3.句子数量:", text2)
# text3 = text.split("\n")
# Max = text3[0]
# for line in text3:
#     if len(line) > len(Max):
#         Max = line
# print("4.最长的一行:", Max)
# lines = text.split("\n")
# longest_line = max(lines, key=len)
# print("4.最长的一行:", longest_line)



# orders = [
#     {"order_id": 1, "user_id": 101, "user_name": "张三", "product": "手机", "price": 2999, "qty": 1, "city": "北京"},
#     {"order_id": 2, "user_id": 102, "user_name": "李四", "product": "耳机", "price": 399, "qty": 2, "city": "上海"},
#     {"order_id": 3, "user_id": 101, "user_name": "张三", "product": "充电器", "price": 89, "qty": 3, "city": "北京"},
#     {"order_id": 4, "user_id": 103, "user_name": "王五", "product": "手机", "price": 2999, "qty": 1, "city": "广州"},
#     {"order_id": 5, "user_id": 102, "user_name": "李四", "product": "数据线", "price": 39, "qty": 5, "city": "上海"},
#     {"order_id": 6, "user_id": 104, "user_name": "赵六", "product": "耳机", "price": 399, "qty": 1, "city": "深圳"},
#     {"order_id": 7, "user_id": 101, "user_name": "张三", "product": "手机壳", "price": 29, "qty": 2, "city": "北京"},
#     {"order_id": 8, "user_id": 103, "user_name": "王五", "product": "充电器", "price": 89, "qty": 1, "city": "广州"},
#     {"order_id": 9, "user_id": 104, "user_name": "赵六", "product": "手机", "price": 2999, "qty": 1, "city": "深圳"},
#     {"order_id": 10, "user_id": 102, "user_name": "李四", "product": "耳机", "price": 399, "qty": 1, "city": "上海"}
# ]
# # 任务1：计算总销售额
# # 任务2：按用户汇总消费额
# # 任务3：找出最畅销的商品
# # 任务4：找出每个用户买得最多的商品
# all_price = sum(order["price"] * order["qty"] for order in  orders)
# print(all_price)
# dict1 = {}
# for order in orders:
#     dict1.setdefault(order.get('user_name'),0)
#     dict1[order.get('user_name')] += order.get('price')*order.get('qty')
# for i,j in sorted(dict1.items(), key=lambda x:x[1], reverse=True):
#     print(f'name:{i},sum:{j}')
# qty_max = {}
# for order in orders:
#     name = order["product"]
#     qty_max[name] = qty_max.get(name, 0) + order["qty"]
# best = max(qty_max, key=qty_max.get)
# print(f"{best},{qty_max[best]}")
#
# # 第一种写法
# user_max = {}
# for order in orders:
#     user = order["user_name"]
#     name = order["product"]
#     qty = order["qty"]
#     if user not in user_max:
#         user_max[user] = {}
#     user_max[user][name] = user_max[user].get(name, 0) + qty
# for user in user_max:
#     best = max(user_max[user], key=user_max[user].get)
#     print(f"{user},{best},{user_max[user][best]}")
# # 第二种写法
# user_max = {}
# for o in orders:
#     u, p, q = o["user_name"], o["product"], o["qty"]
#     user_max.setdefault(u,{})
#     user_max[u][p] = user_max[u].get(p, 0) + q
# for a,b in user_max.items():
#     best = max(b, key=b.get)
#     print(f"{a}:{best},{b[best]}")
# # 双层嵌套写法
# from collections import defaultdict
# user_max = defaultdict(lambda: defaultdict(int))
# for o in orders:
#     user_max[o["user_name"]][o["product"]] += o["qty"]
# for u, d in user_max.items():
#     best = max(d, key=d.get)
#     print(f"{u}: {best}（{d[best]} 件）")
