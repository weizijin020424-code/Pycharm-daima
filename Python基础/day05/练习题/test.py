'''
实现的功能: 搭建框架, 定义功能函数如下:
1. 定义: 显示所有学员信息功能的 show_all_students 函数
2. 定义: 查询单个学员信息功能的 search_student 函数
3. 定义: 修改学员信息功能的 modify_student 函数
4. 定义: 删除学员信息功能的 delete_student 函数
5. 定义: 添加学员信息功能的 add_student 函数
6. 定义：算出学员的平均年龄功能的 average_age 函数
7. 定义：按年龄或者学号排序功能的 sort_students 函数
8. 定义：按年龄区间筛选学员信息功能的 find_by_age_range 函数

'''
import os
def load_file(stu_list):
    '''
    格式化空列表存储文件信息
    :param stu_list:空列表
    :return: 无返回
    '''
    stu_list.clear()
    if os.path.exists("students_message.txt"):
        with open("students_message.txt", "r", encoding='utf-8') as f:
            for line in f:
                line = eval(line.strip())
                stu_list.append(line)


def show_all_students(stu_list):
    '''
    读取列表，展示信息
    :param stu_list:列表 学生信息
    :return:
    '''
    for i in stu_list:
        print(f'姓名：{i.get('name')} 年龄：{i.get('age')} 学号：{i.get('stu_id')}')


def search_student(arg):
    '''
    搜索学生信息
    :param arg: str 姓名/学号
    :return:
    '''
    arg = arg.strip()
    for i in stu_list:
        if i.get('name') == arg or i.get('stu_id') == arg:
            print(f'姓名：{i.get('name')} 年龄：{i.get('age')} 学号：{i.get('stu_id')}')


def modify_student(arg, age):
    '''
    修改学生年龄
    :param arg: str 姓名/学号
    :param age: int 年龄
    :return:
    '''
    search_student(arg)
    for i in stu_list:
        if i.get('name') == arg or i.get('stu_id') == arg:
            i['age'] = int(age)
            print(f'已修改为：姓名：{i.get('name')} 年龄：{i.get('age')} 学号：{i.get('stu_id')}')


def delete_student(arg):
    '''

    :param arg: str 姓名/学号
    :return:
    '''
    arg = arg.strip()
    for i in stu_list:
        if i.get('name') == arg or i.get('stu_id') == arg:
            print(f'已删除：姓名：{i.get('name')} 年龄：{i.get('age')} 学号：{i.get('stu_id')}')
            stu_list.remove(i)


def add_student(name, age, stu_id):
    '''

    :param name: str 姓名
    :param age: int 年龄
    :param stu_id: str 学号
    :return:
    '''
    stu_list.append({'name': name, 'age': int(age), 'stu_id': stu_id})
    print(f'已添加：姓名：{name} 年龄：{age} 学号：{stu_id}')


def average_age():
    '''
    计算全班平均年龄
    :return:
    '''
    avgs = 0
    for i in stu_list:
        avgs += i['age']
    print(f'所有学生平均年龄是:{avgs / len(stu_list)}')


#7. 定义：按年龄或者学号排序功能的 sort_students 函数
def sort_students(num):
    if num == '1':
        sorted_list = sorted(stu_list, key=lambda i: i['age'], reverse=True)
    elif num == '2':
        sorted_list = sorted(stu_list, key=lambda i: i['age'], reverse=False)
    elif num == '3':
        sorted_list = sorted(stu_list, key=lambda i: i['stu_id'], reverse=True)
    else:
        sorted_list = sorted(stu_list, key=lambda i: i['stu_id'], reverse=False)
    for i in sorted_list:
        print(f'姓名：{i.get('name')} 年龄：{i.get('age')} 学号：{i.get('stu_id')}')


#8. 定义：按年龄区间筛选学员信息功能的 find_by_age_range 函数
def find_by_age_range(start, end):
    '''

    :param start: str 开始
    :param end: str 结尾
    :return:
    '''
    start, end = int(start), int(end)
    for i in stu_list:
        if i['age'] >= start and i['age'] <= end:
            print(f'姓名：{i.get('name')} 年龄：{i.get('age')} 学号：{i.get('stu_id')}')


if __name__ == "__main__":
    print('*' * 30)
    print('欢迎使用学生管理系统')
    print('*' * 30)
    stu_list = []
    load_file(stu_list)
    while True:
        #加载
        print('''请选择功能:
        展示学生信息请按 1    查询学员信息请按 2
        修改学员信息请按 3    删除学员请按    4
        添加学员请按    5    查看平均年龄请按 6
        排序展示请按    7    年龄筛选请按    8
        退出请按       0
        ''')
        choose = input()
        if choose == '1':
            show_all_students(stu_list)
        elif choose == '2':
            arg = input('请输入需要查询的学生学号/姓名')
            search_student(arg)
        elif choose == '3':
            arg, age = input('请输入需要修改的学生学号/姓名，请输入需要修改的年龄，使用空格分开').strip().split(' ')
            modify_student(arg, age)
        elif choose == '4':
            arg = input('请输入需要删除的学生学号/姓名')
            delete_student(arg)
        elif choose == '5':
            name, age, stu_id = input('请输入要添加的学生信息：姓名 年龄 学号，使用空格隔开').strip().split(' ')
            add_student(name, age, stu_id)
        elif choose == '6':
            average_age()
        elif choose == '7':
            num=input('''请选择排序方式
            年龄降序  1   年龄升序2
            学号降序  3   学号升序4\n''')
            sort_students(num)
        elif choose == '8':
            start, end = input('请输入要查询的年龄区间，使用空格分离').strip().split(' ')
            find_by_age_range(int(start), int(end))
        elif choose == '0':
            with open("students_message.txt", "w", encoding='utf-8') as f:
                for line in stu_list:
                    line = str(line) + '\n'
                    f.write(line)
            print('感谢使用')
            break