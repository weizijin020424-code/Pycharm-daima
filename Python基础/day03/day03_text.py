
"""
函数：封装好的，可以反复使用的，其有特功能的代码段,使用def关键字定义函数
格式：def 函数名(参数)：
         函数内容
         return 返回  参数和return可以省略

参数：
参数的格式根据函数功能定义
形式和实参要一一对应
参数的位置可以调换
默认参数要写在最后
默认参数：如果传新的参数，会覆盖默认参数
不定长的参数：*args把所有参数打包成元祖传入 **kwargs打包成字典传入，传参的时候要一对一对的传

返回值：return 返回我们需要的数据，可以通过int打印，也可以赋值给变量

说明文档：函数的说明书，写清楚函数功能，参数含义和格式

函数的嵌套：可以在一个函数内部调用另，一个函数
"""

# def count_1(num1,num2,num3=30):
#     result = num1 + num2 - num3
#     print(result)
# count_1(20,30,10)
#
# def func1(**kwarg):
#      print(kwarg)
# func1(name='小明',age=17,sex='男')
#
# def func2(*args):
#      print(args)
# func2(1,2,'as',[2,4,5])

# def func3(num1,num2):
#     """
#     两个数字相加
#     :param num1:第一个加数 int
#     :param num2:第二个加数 int
#     :return:返回相加的结果
#     """
#     result = num1 + num2
#     return result
# result = func3(1,2)
# print(result)

# total = 0
# def func4():
#     global total
#     total = 40
#     return  total
# func4()
# print(total)

# total = 0
# def func4():
#     global total
#     total = 20
#     num = func3(1,2)
#     return  total + num
# print(func4())




# # 题目：写一个函数 create_user(name, age=18, city='北京')，返回一个字典包含用户信息。如果不传 age 和 city，使用默认值
# def create_user(name='wei', age=18, city='北京'):
#     """
#     创建一个用户信息的字典
#     :param name:用户的姓名
#     :param age:用户的年龄
#     :param city:用户的地址
#     :return:用户信息的字典
#     """
#     user_info = {
#         'name': name,
#         'age':age,
#         'city':city
#     }
#     return user_info#另一种写法return {'name':name, 'age':age,'city': city}
# print(create_user())

# # 题目：写一个函数 print_info(**kwargs)，接收任意数量的关键字参数，按 "键: 值" 格式逐行打印
# def print_info(**kwargs):
#     """
#     :param kwargs: 字典里的值
#     """
#     for key,value in kwargs.items():
#         print(f"{key}:{value}")#print(key,value)
# print_info(name='wei',age=18, city='北京')

# # 题目：定义一个函数 is_even(num)，如果 num 是偶数返回 True，否则返回 Fals
# def is_even(num):
#     # if num %2 == 0:
#     #     return  True
#     # else:
#     #     return  False
#     return True if num %2 == 0 else False
#
#
# # 题目：定义一个函数 max_of_two(a, b)，返回 a 和 b 中较大的那个数
# def max_two(a,b):
#     return a if a>b else b
#
# # 题目：定义一个函数 filter_even(nums)，接收一个数字列表， 返回一个新列表，只包含原列表中的偶数
# def filter_even(nums):
#     new_num = []
#     for num in nums:
#         if num %2 == 0:
#           new_num.append(num)
#     return new_num
# new=filter_even([1,2,3,4,5,6,7,8,9,10])
# print(new)
#
# # 题目：定义一个函数 is_palindrome(text)， 判断 text 是否回文（正着读和反着读一样），返回 True 或 False
# # 例如 "racecar" 是回文，"hello" 不是
# def is_palindrome(text):
#     return True if text == text[::-1] else False
# print(is_palindrome("hello"),is_palindrome("racecar"))


"""
print("a","b",sep=' ',end=" ")   # sep 表示当打印多个内容时，它们之间用什么隔开（默认是一个空格）；end 表示打印结束后以什么结尾（默认是换行符 \n，这里改成了空格，意味着下一个 print 不会换行）
range(5)                         # 生成一个整数序列
range(1,5,1)                     # 带参数的 range()，格式是 range(起始值, 结束值, 步长)
print(type(1))                   # 查看数据的类型
len([1,2,3,4,5])                 # 获取长度
sum([1,2,3,4,5])                 # 求和
print(isinstance(True,int))      # 判断类型
print(abs(-3))                   # abs 绝对值
print(eval("[111]"))             # 执行字符串表达式
print(round(3.141519,16660))     # round 四舍五入保留前两位小数
import random
print(random.randint(1, 10)) # 随机生成一个1到10之间的整数，并打印出来
max                              # 最大值
min()                            # 最小值
sorted()                         # 排序


if __name__ == '__main__':       #确保某些代码只在当前文件被直接运行时才执行，而当这个文件被别人导入（import）时，这些代码不会自动运行

"""

# # 示例
# students = [("Alice", 85), ("Bob", 92), ("Charlie", 78)]
# products = [
#     {"name": "laptop", "price": 1000},
#     {"name": "phone", "price": 500},
#     {"name": "tablet", "price": 300}
# ]
# print(min(students, key=lambda x: x[1]))
# print(max(products, key=lambda x: x['price']))
# print(sorted(products, key=lambda x: x['price'], reverse=True))
# list1 = ['ad', 'dsffdgfn', '4']
# print(max(list1, key=len))
# student = {'数学': 59, '英语': 92, '语文': 78}
# for i in student.items():
#     print(i)
# print(dict(sorted(student.items(), key=lambda x: x[1], reverse=True)))
# print(list1.count("4"))

# students = {
#     's001': {'name': '张三', 'scores': {'数学': 59, '英语': 92, '语文': 78}},
#     's002': {'name': '李四', 'scores': {'数学': 95, '英语': 88, '语文': 91}},
#     's003': {'name': '王五', 'scores': {'数学': 72, '英语': 55, '语文': 80}},
#     's004': {'name': '赵六', 'scores': {'数学': 88, '英语': 79, '语文': 95}},
# }
# def get_student_average(student_id):
#     student_scores = students[student_id]['scores']
#     average = sum(student_scores.values()) / len(student_scores)
#     return average
# print(get_student_average('s001'))
# def get_student_average(student_id):
#     total = sum(students[student_id]['scores'].values())
#     num = len(students[student_id]['scores'])
#     return round(total/num, 2)
# print(get_student_average('s004'))
#
# def get_top_student():
#     max_student = max(students.values(),key=lambda x:sum(x.get('scores').values()))
#     max_score = sum(max_student['scores'].values())
#     return max_student['name'],max_score
# print(get_top_student())
#
# def get_failing_students():
#     failing_list = []
#     for stu_id, stu_info in students.items():
#         scores = stu_info['scores']
#         for score in scores.values():
#             if score < 60:
#                 failing_list.append(stu_info['name'])
#                 break
#     return failing_list
# print(get_failing_students())
#
# def unique_sorted(nums):
#     unique_set = set(nums)
#     sorted_list = sorted(unique_set)
#     return sorted_list
# print(unique_sorted([1,2,3,4,5,6,7]))
#
# def sort_by_abs(nums):
#     sorted_list = sorted(nums, key=abs)
#     return sorted_list
# print(sort_by_abs([1,2,3,4,5,6,7,8,9,10]))



