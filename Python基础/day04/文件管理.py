"""
文件管理
文件：文本txt
作：创建，打开，写入，关闭
路径：绝对路径：D:/Pycharm/PycharmProjects/PythonProject10
     相对路径：相对于当前文件的位置 test_01 ./test_01 上一级../test_01
open打开文件
打开方式：r read 只读；文件不存在会报错  指针在最前面
        w write 只覆盖写；文件不存在会自动创建一个；文件存在打开时清除掉原本的内容  指针在最前面
        a append 追加写；文件不存在会自动创建一个；文件存在会在文件内容最后去追加内容  指针在最末尾
        r+ 可读可写；文件不存在会报错  指针在最前面
        w+ 可读可写；文件不存在会自动创建一个；文件存在打开时清除掉云本的内容  指针在最前面
        a+ 可读可写；文件不存在会自动创建一个；文件存在会在文件内容最后去追加内容  指针在最后面
指针调到最前面 seek(0)  调到最后面seek(0,2)
读取方法：read()全部读取 readline()只读一行 readlines()读取所有行打包成列表返回
with 关键字  帮助我们自动关闭文件
"""
# # 1.在代码同级新建 student.txt，写入3行学生姓名
# with open('student.txt','w',encoding='utf-8') as f:
#     f.write("唐三\n王林\n石昊\n")

# # 2.读取 student.txt 全部内容并打印
# with (open("student.txt", "r", encoding="utf-8") as f):
#     print(f.read())

# # 3.在文件末尾追加2个新学生名字
# with open("student.txt", "a", encoding="utf-8") as f:
#     f.write("萧炎\n方源\n")

# # 4.读取文件每一行，循环打印所有名字
# with open("student.txt", "r", encoding="utf-8") as f:
#     for l in f:
#         print(l)

# # 5.逐行读取文件，打印时去掉每行末尾的
# with open("student.txt", "r", encoding="utf-8") as f:
#     for line in f:
#         print(line.rstrip('\n'))




