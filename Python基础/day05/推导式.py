"""
列表推导式 list comprehension
字典推导式 dict comprehension
集合推导式 set comprehension
生成器表达式 generator expression

[] 列表推导式，返回**列表**
{k:v} 字典推导式，返回**字典**
{val} 集合推导式，返回**集合**
() 生成器表达式，返回**生成器**（不一次性把所有数据载入内存）
"""

# list1 = [1,2,3,4,5,6,7,8,9,10]
# new_list = []
# for i in list1:
#     if i%2 == 0:
#         new_list.append(i)
# print(new_list)
# new_list = [i for i in list1 if i%2==0]
# print(new_list)
#
# names = ['张三', '李四', '王五']
# new = []
# for i in names:
#     new.append(i[0])
# print(new)
# new = [i[0] for i in names]
# print(new)
#
# # {1: 1, 2:4, 3:9}
# dict1 = {i:i**2 for i in range(1,6)}
# print(dict1)

# 用户输入两个数字，计算它们的商。如果用户输入非数字或除数为 0，程序不要崩溃，而是提示用户重新输入
old_dict = {"a":5,"b":12,"c":15,"d":3}
new_dict = {k:v for k,v in old_dict.items() if v > 10}
print(new_dict)






# ----------10.2 1练习题----------
# ----------正常写----------
# 1.推导式生成1~20能被3整除的数字列表
list1 = [i for i in range(1, 21) if i % 3 == 0]
print(list1)
# 2.给定列表 ["apple","banana","pear","orange"]，筛选长度大于5的字符串
list2 = ["apple","banana","pear","orange"]
res = [fruit for fruit in list2 if len(fruit) > 5]
print(res)
# 3.字典推导式交换key和value（原字典数值不重复）
old_dict = {"a":1, "b":2, "c":3}
new_dict = {v: k for k, v in old_dict.items()}
print(new_dict)
# 4. 列表转换成字典  list = ['姓名：张三', '性别：男', '年龄：25']
list3 = ['姓名：张三', '性别：男', '年龄：25']
info_dict = {item.split('：')[0]: item.split('：')[1] for item in list3}
print(info_dict)
# ----------加上异常捕获----------
# 1.推导式生成1~20能被3整除的数字列表
try:
    list1 = [i for i in range(1, 21) if i % 3 == 0]
    print(list1)
except Exception as e:
    print(f"第1题出错：{e}")
# 2.给定列表 ["apple","banana","pear","orange"]，筛选长度大于5的字符串
try:
    list2 = ["apple", "banana", "pear", "orange"]
    res = [fruit for fruit in list2 if len(fruit) > 5]
    print(res)
except Exception as e:
    print(f"第2题出错：{e}")
# 3.字典推导式交换key和value（原字典数值不重复）
try:
    old_dict = {"a": 1, "b": 2, "c": 3}
    new_dict = {v: k for k, v in old_dict.items()}
    print(new_dict)
except Exception as e:
    print(f"第3题出错：{e}")
# 4. 列表转换成字典，这里最容易出现异常，单独捕获split错误
try:
    list3 = ['姓名:张三', '性别:男', '年龄:25']
    info_dict = {item.split(':')[0]: item.split(':')[1] for item in list3}
    print(info_dict)
except IndexError as e:
    print(f"第4题：分割后索引越界！缺少冒号:，错误信息：{e}")
except Exception as e:
    print(f"第4题其他错误：{e}")