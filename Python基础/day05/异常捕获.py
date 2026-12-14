

"""
异常捕获：try except
捕获所有异常：Exception
捕获特定异常，其他异常正常报错
异常类型速查表
异常名称	        触发条件	        示例
ZeroDivisionError	除以 0	        10 / 0
ValueError	        类型转换失败	    int("abc")
TypeError	        类型不匹配	    "1" + 1
IndexError	        索引越界	        [1,2][5]
KeyError	        字典键不存在	    {"a":1}["b"]
FileNotFoundError	文件不存在	    open("xxx.txt")
NameError	        变量未定义	    print(a)（a 没定义）
AttributeError	    属性不存在	    "abc".length()
else 在程序没有发生异常的时候运行  finally 不管有没有发生异常，都运行
raise 主动抛出异常
"""
# def div(a,b):
#     if b == 0:
#         raise ZeroDivisionError ('除数输入不能为0')
#     return a/b
# try:
#     print(div(3,0))
# except Exception as e:
#     print(e)
# except ZeroDivisionError:
#     print('除数输入不能为0')
# else:
#     print('没有发生异常')
# finally:
#     print('运行结束')

# # 用户输入两个数字，计算它们的商。如果用户输入非数字或除数为 0，程序不要崩溃，而是提示用户重新输入
# while True:
#     try:
#         a = float(input("被除数："))
#         b = float(input("除数："))
#         print(a / b)
#         break
#     except ValueError:
#         print("请输入数字！请重新输入\n")
#     except ZeroDivisionError:
#         print("除数不能为 0！请重新输入\n")
# # 示例写法
# while True:
#     try:
#         num1 = int(input("请输入被除数："))
#         num2 = int(input("请输入除数："))
#         print(num1/num2)
#         break
#     except ZeroDivisionError:
#         print("除数不能为0，请重新输入")
#     except ValueError:
#         print("只能进行数字计算，请重新输入")






