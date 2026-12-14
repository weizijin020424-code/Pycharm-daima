"""
实现的功能: 搭建框架, 定义功能函数如下:
1. 定义: 显示所有学员信息功能的 show_all_students 函数
2. 定义: 查询单个学员信息功能的 search_student 函数
3. 定义: 修改学员信息功能的 modify_student 函数
4. 定义: 删除学员信息功能的 delete_student 函数
5. 定义: 添加学员信息功能的 add_student 函数
6. 定义：算出学员的平均年龄功能的 average_age 函数
7. 定义：按年龄或者学号排序功能的 sort_students 函数
8. 定义：按年龄区间筛选学员信息功能的 find_by_age_range 函数
"""
class Student:
    def __init__(self,path):
        self.path = path
        self.massage=self.__show_all_students()
    def __show_all_students(self):
        """
        获取全部学生信息
        :return: 学生信息列表
        """
        message = []
        with open(self.path,'r', encoding="utf-8") as f:
            for line in f:
                message.append(eval(line.strip()))
        return message

    def search_student(self,key1, value1):
        """
        查找指定学生信息
        :param key1: name/stu_id
        :param value1: 小红/002
        :return: 如找到返回学生信息  未找到返回None
        """
        student = None
        for i in self.massage:
            for k, v in i.items():
                if k == key1 and v == value1:
                    student = i
        return student

    def modify_student(self,key1, value1, key2, value2):
        """
        修改学生信息
        :param key1: 需要修改的学生name/age/stu_id  str
        :param value1: 小明(str)/18(int)/003(str)
        :param key2: 更新的name/age/stu_id  str
        :param value2: 更新的值
        """
        message = self.massage
        date = '未找到该学生信息'
        for i in message:
            for k, v in i.items():
                if k == key1 and v == value1:
                    i[key2] = value2
                    date = "修改成功"
        if date == "修改成功":
            with open(self.path,'w', encoding="utf-8") as f:
                for i in message:
                    f.write(str(i))
                    f.write('\n')
        return date

    def delete_student(self,key1, value1):
        """
        删除学生信息
        :param key1: name/age/stu_id  str
        :param value1: "小明/18/003"
        """
        message = self.massage
        new_message = [i for i in message if i[key1] != value1]
        if new_message == message:
            date = "未找到该学生信息"
        else:
            date = "删除成功"
            with open('students_message.txt','w', encoding="utf-8") as f:
                for i in new_message:
                    f.write(str(i))
                    f.write('\n')
        return date

    def add_student(self,name, age, stu_id):
        """
        新增学生信息
        :param name: 学生姓名
        :param age: 学生年龄
        :param stu_id: 学生学号
        """
        message = self.massage
        message.append({'name': name, 'age': age, 'stu_id': stu_id})
        with open('students_message.txt', 'w', encoding="utf-8") as f:
            for i in message:
                f.write(str(i))
                f.write('\n')
        return '添加成功'

    def average_age(self):
        """
        算出学生的平均年龄
        :return: 学生平均年龄，保留2位小数
        """
        message = self.massage
        total = 0
        for i in message:
            total += i['age']
        return round(total/len(message), 2)

    def sort_students(self,arg, reverse=False):
        """
        按照年龄或者学号排序
        :param arg: 年龄age/学号stu_id  str
        :param reverse: 升序还是降序，默认升序
        :return: 排序后的学生列表
        """
        message = self.massage
        new_message = sorted(message, key=lambda i: i[arg], reverse=reverse)
        return new_message

    def find_by_age_range(self,age1, age2):
        """
        查找年龄在指定范围内的学生
        :param age1: 年龄范围
        :param age2: 年龄范围
        :return: 符合条件的学生列表
        """
        message = self.massage
        new_message = [i for i in message if age1 <= i['age'] <= age2]
        return new_message
a=Student('students_message.txt')
print(a.massage)