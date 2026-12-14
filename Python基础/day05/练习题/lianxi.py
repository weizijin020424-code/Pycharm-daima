# 实现的功能: 搭建框架, 定义功能函数如下:
import os,re
file_name = "students_message.txt"
# 正则提取学员数据
pat = re.compile(r"'name':\s*'(.+?)',\s*'age':\s*(\d+),\s*'stu_id':\s*'(.+?)'")
# 读取文件得到学生列表
def get_stu_list():
    stus = []
    # 判断文件是否存在
    if os.path.exists(file_name):
        f = open(file_name,"r",encoding="utf-8")
        lines = f.readlines()
        f.close()
        for line in lines:
            res = pat.search(line)
            if res:
                name = res.group(1)
                age = int(res.group(2))
                sid = res.group(3)
                stus.append({"name":name,"age":age,"stu_id":sid})
    return stus
# 保存回文件
def save(stu_list):
    f = open(file_name,"w",encoding="utf-8")
    for s in stu_list:
        f.write(f"{{'name':'{s['name']}','age':{s['age']},'stu_id':'{s['stu_id']}'}}\n")
    f.close()

# 1. 定义: 显示所有学员信息功能的 show_all_students 函数
def show_all_students():
    stus = get_stu_list()
    for s in stus:
        print(s["name"], s["age"], s["stu_id"])
show_all_students()

# 2. 定义: 查询单个学员信息功能的 search_student 函数
def search_student(sid):
    stus = get_stu_list()
    for s in stus:
        if s["stu_id"] == sid:
            print("找到：",s["name"],s["age"],s["stu_id"])
            return
    print("没找到该学员")
search_student("003")

# 3. 定义: 修改学员信息功能的 modify_student 函数
def modify_student(sid,new_name,new_age):
    stus = get_stu_list()
    for i in range(len(stus)):
        if stus[i]["stu_id"] == sid:
            stus[i]["name"] = new_name
            stus[i]["age"] = new_age
            save(stus)
            print("修改完成",stus[i]["name"],stus[i]["age"],stus[i]["stu_id"])
            return
    print("找不到该学员，修改失败")
modify_student("009","张大",21)

# 4. 定义: 删除学员信息功能的 delete_student 函数
def delete_student(sid):
    stus = get_stu_list()
    new_stus = []
    for s in stus:
        if s["stu_id"] != sid:
            new_stus.append(s)
    if len(new_stus) < len(stus):
        save(new_stus)
        print(f"学号{sid} 删除成功")
    else:
        print("删除失败，没有该学员")
delete_student("009")

# 5. 定义: 添加学员信息功能的 add_student 函数
def add_student(name,age,sid):
    stus = get_stu_list()
    for s in stus:
        if s["stu_id"] == sid:
            print("学号重复，添加失败")
            return
    stus.append({"name":name,"age":age,"stu_id":sid})
    save(stus)
    print("添加成功",name,age,sid)
add_student("小张", 20, "009")

# 6. 定义：算出学员的平均年龄功能的 average_age 函数
def average_age():
    stus = get_stu_list()
    total = 0
    count = len(stus)
    if count == 0:
        print("没有学员")
        return
    for s in stus:
        total = total + s["age"]
    avg = total / count
    print("平均年龄：",avg)
average_age()

# 7. 定义：按年龄或者学号排序功能的 sort_students 函数
def sort_students(sort_key):
    stus = get_stu_list()
    if sort_key == "age":
        stus.sort(key=lambda x:x["age"])
    elif sort_key == "stu_id":
        stus.sort(key=lambda x:x["stu_id"])
    else:
        print("只能填 age 或者 stu_id")
        return
    for s in stus:
        print(s["name"],s["age"],s["stu_id"])
sort_students("age")

# 8. 定义：按年龄区间筛选学员信息功能的 find_by_age_range 函数
def find_by_age_range(min_a,max_a):
    stus = get_stu_list()
    res = []
    for s in stus:
        if min_a <= s["age"] <= max_a:
            res.append(s)
    print(f"--年龄 {min_a}~{max_a} 的学员--")
    if len(res)==0:
        print("无数据")
    for s in res:
        print(s["name"],s["age"],s["stu_id"])
find_by_age_range(18,20)



