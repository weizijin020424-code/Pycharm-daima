"""
序列化和反序列化：把内存中运行的对象转化成可存储或可运输的格式，这叫序列化；
把接收到的对象转换回对应的格式，叫反序列化
python常用序列化手段：json
JSON:
特点：
文本格式，人类可读
跨语言（所有编程语言都支持）
支持的数据类型有限（字符串、数字、布尔、列表、字典、None）

普通 Python 字符串                       JSON 字符串
格式要求  无要求，想怎么写都行               必须严格符合 JSON 语法
引号      单引号、双引号、三引号都行         必须是双引号
布尔值    True / False                  必须是小写 true / false
空值      None                          必须是 null
键名      可以是任何字符串                 必须用双引号包裹
用途      显示、打印、拼接                 数据传输、文件存储、跨语言通信
"""
import json

# list1 = [12, 'sjddff', {'name':'小明'}, True, False]
# list2 = json.dumps(list1, ensure_ascii=False)
# print(list2)
# list3 = json.loads(list2)
# print(list3)

student = [{'name':'小明', 'age':17, "及格":True}, {'name':'小红', 'age':17, "及格":False}]
with open('student.json', 'w', encoding='utf-8') as f:
    json.dump(student, f, ensure_ascii=False, indent=4)
with open('student.json', 'r', encoding='utf-8') as f:
    print(json.load(f))