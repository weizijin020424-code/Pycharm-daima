# 变量
# name = "魏子金"
# age = 24
# print(name,age)
# 数据类型
# 字符串 ‘’ “” “”“”“” str


"""
变量：临时性，可变性
字符串：str '' "" """"""
整形：int 存整数
浮点型：float 存小数的
布尔型：bool True Falses
"""

# str_test1 = "10.12"
# str_test2 = '老师说：好好学习'
#
# num1 = 10
# print(type(num1))
#
# num2 = 10.7
# print(type(num2))
#
# num3 = True
# num4 = str(num1)
# print(num3 == 1)


"""
容器：
列表：list []
字典：dict {key:value,key2:value2}
元祖：tuple (1,2,'zhangsan') 不可变
集合：set {1,1，1，'张三',18} 会去重不重复，无序
添加单个数据：add()  批量添加：update()
删除数据：discard() remove()
"""

# list1 = [1,2,3,"sdas",False]
# print(list1[-1])
# print(len(list1))

# dict1 = {'姓名': 'Alexander','age':24,'sex':'男','adult':True}
# print(dict1['姓名'])
# print(len((dict1)))
# print(dict1.keys())
# print(dict1.values())

# tuple1 = (1,'hello',True)
# print(tuple1[1])

# set1 = {1,1,1,'张三',True}
# print(set1)
# set1 = {1,2,3,4,5}
# set2 = set([1,2,3,4,5])
# set2 = set('abcd')
# set1 = set()
# set1 = frozenset({1,2,3,4,5})
# set1.add(1)
# print(set1)


"""
1、%s:字符串、整数、浮点数、列表、字典、布尔值  print("姓名是%s”%name)
2、%d:整数、浮点数截断、布尔值转整数
3、%f:浮点数、整数(自动转换为浮点数)
4、%r:格式化任意数据类型，调用python的repr()内置函数
"""
# num5 = 20.6
# print(f"字典 %s" %dict1)
# print("变量 %f" %num5)
# print(f"数字:{num5+10}")
# print((10*5),(10+5))
# name2 = '张三'
# print(f'{name2:<10}')

# name1 = input("你的名字：")
# print(name1)

# hanburger = 10
# cole = 5
# chicken = 15
# chip = 6
# print("欢迎光临，很高兴为您服务。")
# while True:
#     food1 = input("本店有多种食物饮料，请问您需要什么：")
#     if food1 == "退出":
#         print("感谢光临，再见！你是来拉屎的吧")
#         break
#
#     if food1 == "汉堡":
#         num = hanburger
#     elif food1 == "可乐":
#         num = cole
#     elif food1 == "炸鸡":
#         num = chicken
#     elif food1 == "薯条":
#         num = chip
#     else:
#         num = 0
#     if num == 0:
#         print("本店没有这款")
#     else:
#         while True:
#             price1 = int(input(f"您点了{food1},一共{num}，请付款："))
#             if price1 >= num:
#                 print(f'找零{price1 - num}')
#                 break
#             else:
#                 print(f'还需支付{num - price1}元')

# products = {"汉堡":10,"可乐":5,"炸鸡":15,"薯条":7}
# print("欢迎光临，很高兴为您服务。")
# first = True
# while True:
#     if first:
#         food1 = input("本店有多种食物饮料，请问您需要什么：")
#         first = False
#     else:
#         food1 = input("请问您还需要什么：")
#     if food1 == "退出":
#         print("感谢光临，再见！")
#         break
#     num = products.get(food1)
#     if num is None:
#         print("本店没有")
#     else:
#         while True:
#             try:
#                 price1 = int(input(f"您点了{food1},一共{num}元，请付款："))
#                 if price1 >= num:
#                     print(f'找零{price1 - num}元')
#                     break
#                 else:
#                     print(f'还需支付{num - price1}元')
#             except ValueError:
#                 print("输入错误，请输入数字！")


"""
列表：
查看，用索引查看 正向：从0开始 反向：从-1开始 查看长度：len()
增加数据：增加单个数据 append()，批量增加数据 extend() 两个列表进行拼接 在指定的索引位置添加数据insert()
修改数据：通过索引赋值
删除：通过索引删除pop() 直接删除数据
清空：clear()
"""
# list1 = [1, 2, 3]
# list2 = [4, 5, 6]

# list1.append(4)
# print(list1)

# list1.insert(0,3)
# print(list1)

# list3 = list1 + list2
# print(list3)

# list1[0] = 99
# print(list1)

# list_new = list1 * 2
# print(list_new)

# list1.remove(3)
# print(list1)

# fruits = ['apple', 'banana', 'cherry', 'date']
# fruits.append('elderberry')
# fruits.insert(fruits.index('banana')+1,'blueberry')#fruits.insert(2,'blueberry')
# fruits.remove('date')
# fruits[fruits.index('cherry')]='coconut'# fruits[3]='coconut'
# print(fruits)

"""
切片
"""

list_new = list(range(21))
# print(list_new)
# print(list_new[3:11])
# print(list_new[:11])
# print(list_new[10:])
# print(list_new[::2])
# print(list_new[-5:])
# print(list_new[::-1])
# print(list_new[-1:-5:-1])

# list_new = list(range(1,21))
# print(list_new[:5])#用切片取出前5个数
# print(list_new[-1:-6:-1])#用切片取出最后5个数
# print(list_new[4:14])#用切片取出索引从5到15（不包含15）的所有数
# print(list_new[1::2])


"""
字典
查看数据：dict1[key]  dict1.get(key)
添加/更新数据：dict1[key]=value  批量添加：update()
删除数据：pop()
清空：clear()
"""

# dict1 = {'name':'张三','age':18,'sex':'男'}
# dict2 = {'class':'三班','school':"第一中学"}
# dict1.update({'class':'三班','school':"第一中学"})
# dict1['class'] = "三班"
# dict1['age'] = "24"
# dict1.pop('sex')
# dict1.clear()
# print(dict1.keys())
# print(dict1.values())
# print(dict1)

# student = {'name': 'Bob', 'age': 20, 'grade': 'A'}
# student.update({'major':'Computer Science'})
# student['grade'] = 'A+'
# student.pop('age')
# # print(student.get('phone', 'Not provided'))
# extra = {'city': 'New York', 'grade': 'B'}
# student.update(extra)
# print(student)


"""
数据结构：
不可变：元组，不可变集合，整型，浮点型，字符串
可变：列表，字典，不可集合
"""








