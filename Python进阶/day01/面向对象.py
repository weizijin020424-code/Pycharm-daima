"""

面向过程：直接调用函数（直接找工程师干活）
面向对象：把函数封装进类 类--实例化--调用函数（公司老板--分配项目经理--找工程师干活）
类：
属性（存储数据的空间，存储公用的数据）：类属性，实例属性（self）
方法（函数）：隐藏方法_约定俗成的隐藏 __隐藏方法    公开方法
类的三个特性：封装，继承，多态
魔术方法，魔法方法 __init__  __str__
"""
# 示例
# class Student:
#     school = "第一中学"
#
#     def __init__(self, path):
#         self.path = path
#         self.message = self.__show_all_students()
#
#     def __show_all_students(self):
#         """
#         获取全部学生信息
#         :return: 学生信息列表
#         """
#         message = []
#         with open(self.path, 'r', encoding="utf-8") as f:
#             for line in f:
#                 message.append(eval(line.strip()))
#         return message
#
#     def search_student(self, key1, value1):
#         """
#         查找指定学生信息
#         :param key1: name/stu_id
#         :param value1: 小红/002
#         :return: 如找到返回学生信息  未找到返回None
#         """
#         message = self.message
#         student = None
#         for i in message:
#             for k, v in i.items():
#                 if k == key1 and v == value1:
#                     student = i
#         return student
#
#     def modify_student(self, key1, value1, key2, value2):
#         """
#         修改学生信息
#         :param key1: 需要修改的学生name/age/stu_id  str
#         :param value1: 小明(str)/18(int)/003(str)
#         :param key2: 更新的name/age/stu_id  str
#         :param value2: 更新的值
#         """
#         message = self.message
#         date = '未找到该学生信息'
#         for i in message:
#             for k, v in i.items():
#                 if k == key1 and v == value1:
#                     i[key2] = value2
#                     date = "修改成功"
#         if date == "修改成功":
#             # 原代码为 'students_message.txt'，为了与 self.path 统一，此处改为 self.path
#             with open(self.path, 'w', encoding="utf-8") as f:
#                 for i in message:
#                     f.write(str(i))
#                     f.write('\n')
#         return date
#
#     def delete_student(self, key1, value1):
#         """
#         删除学生信息
#         :param key1: name/age/stu_id  str
#         :param value1: "小明/18/003"
#         """
#         message = self.message
#         new_message = [i for i in message if i[key1] != value1]
#         if new_message == message:
#             date = "未找到该学生信息"
#         else:
#             date = "删除成功"
#             # 原代码为 'students_message.txt'，此处改为 self.path
#             with open(self.path, 'w', encoding="utf-8") as f:
#                 for i in new_message:
#                     f.write(str(i))
#                     f.write('\n')
#         return date
#
#     def add_student(self, name, age, stu_id):
#         """
#         新增学生信息
#         :param name: 学生姓名
#         :param age: 学生年龄
#         :param stu_id: 学生学号
#         """
#         message = self.message
#         message.append({'name': name, 'age': age, 'stu_id': stu_id})
#         # 原代码为 'students_message.txt'，此处改为 self.path
#         with open(self.path, 'w', encoding="utf-8") as f:
#             for i in message:
#                 f.write(str(i))
#                 f.write('\n')
#         return '添加成功'
#
#     def average_age(self):
#         """
#         算出学生的平均年龄
#         :return: 学生平均年龄，保留2位小数
#         """
#         message = self.message
#         total = 0
#         for i in message:
#             total += i['age']
#         return round(total/len(message), 2)
#
#     def sort_students(self, arg, reverse=False):
#         """
#         按照年龄或者学号排序
#         :param arg: 年龄age/学号stu_id  str
#         :param reverse: 升序还是降序，默认升序
#         :return: 排序后的学生列表
#         """
#         message = self.message
#         new_message = sorted(message, key=lambda i: i[arg], reverse=reverse)
#         return new_message
#
#     def find_by_age_range(self, age1, age2):
#         """
#         查找年龄在指定范围内的学生
#         :param age1: 年龄范围
#         :param age2: 年龄范围
#         :return: 符合条件的学生列表
#         """
#         message = self.message
#         new_message = [i for i in message if age1 <= i['age'] <= age2]
#         return new_message
#
# student1 = Student('students_message.txt')
# print(student1.message)
#
# class Student2(Student):
#
#     def __init__(self,path,name):
#         super().__init__(path)
#         self.name = name
#
#     def search_student(self):
#         return self.name
#
# student_s=Student2('students_message.txt', "张三")
# student_f=Student('students_message.txt')
# print(student_s.search_student('name','小明'))
# print(student_f.search_student('name','小明'))
# print(student_s.search_student())



# class Calculator:
#     def __init__(self, factor):
#         self.factor = factor          # 系数
#
#     def add(self, a, b):
#         return (a + b) * self.factor
#
#     def sub(self, a, b):
#         return (a - b) * self.factor
#
#     def mul(self, a, b):
#         return (a * b) * self.factor
#
#     def div(self, a, b):
#         return (a / b) * self.factor
#
# c = Calculator(2)

























































































































































































































