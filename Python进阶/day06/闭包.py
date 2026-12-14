"""
闭包：函数+外部变量  把他们两个打包保存
三个必要条件：有嵌套函数，内部函数要引用外部的变量，return内部函数num
轻量级的类
功能：数据持久化，内部数据隐藏，工厂函数，装饰器底部落实
"""
# def outer():
#     num = 0
#     def inner():
#         nonlocal num
#         num += 1
#         return num
#     return inner

# def outer(x):
#     def inner(y):
#         return x ** y
#     return inner

# f = outer(2)
# print(f(2))
# print(f.__closure__)
# print(f.__closure__[0].cell_contents)
# f = outer(2)
# print(f(3))

"""
装饰器：闭包+函数 函数作为参数传入
作用：把一个函数作为一个参数传入，在函数原有功能上加一些新的功能，不破坏原有数据
"""

'''
计算一个函数，运行花了多少时间
def 装饰器名字(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        新增的功能
        result=func(*args, **kwargs)
        新增功能
        return result
    return wrapper

装饰器需要传参:
def 装饰器名字(参数):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            新增功能
            result=func(*args, **kwargs)
            新增功能
            return result
        return wrapper
    return decorator
'''

# # 写一个装饰器@add_sign —— 返回结果追加后缀
# #
# # > 让函数的返回结果后面加上 " --- 来自Python"
# def add_sign(func):
#     def wrapper(*args,**kwargs):
#         result = func(*args,**kwargs)
#         return result + " --- 来自Python"
#     return wrapper
#
# @add_sign
# def say_hello():
#     return "你好"
#
# print(say_hello())


# # 写一个装饰器@accepts —— 类型检查装饰器
# # > 接收一个类型（如 `str` / `int`），检查函数**第一个参数**是否是该类型，不是则抛 `TypeError`
# def accepts(data_type):
#     def decorator(func):
#         def wrapper(arg, *args, **kwargs):
#             if not isinstance(arg, data_type):
#                 raise TypeError(f"参数必须是 {data_type.__name__} 类型")
#
#             return func(arg, *args, **kwargs)
#
#         return wrapper
#     return decorator
#
# @accepts(str)
# def say_hello(name):
#     return f"你好，{name}！"


# # 写一个装饰器@repeat(n) —— 重复执行（带参数 + 通用）
# # > 让函数重复执行 `n` 次，返回最后一次结果
# def repeat(n):
#     def decorator(func):
#         def wrapper(*args, **kwargs):
#             result = None
#             for _ in range(n):
#                 result = func(*args, **kwargs)
#             return result
#         return wrapper
#     return decorator
#
# @repeat(3)
# def say_hello(name):
#     print("你好，", name)
#     return "执行完成"
#
# result = say_hello("小明")
# print(result)


# # 多个装饰器叠加的情况
# import functools
#
# def A(func):
#     @functools.wraps(func)
#     def wrapper(*args, **kwargs):
#         result = func(*args, **kwargs)
#         return result + '_来自A'
#     return wrapper
#
# def B(func):
#     @functools.wraps(func)
#     def wrapper(*args, **kwargs):
#         result = func(*args, **kwargs)
#         return result + '_来自B'
#     return wrapper
#
# @B
# @A
# def f1():
#     return 'hello'
#
# print(f1())



# #  手写一个装饰器，统计函数被调用次数
# # > 要求：每次调用打印"第 N 次调用"。
# from functools import wraps
#
# def count_calls(func):
#     count = 0
#
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         nonlocal count
#         count += 1
#         print(f"第 {count} 次调用")
#         return func(*args, **kwargs)
#     return wrapper
#
# @count_calls
# def hello():
#     print("你好！")
#
# hello()
# hello()
# hello()

# # 多装饰器版本
# from functools import wraps
#
# def count_calls(func):
#     count = 0
#
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         nonlocal count
#         count += 1
#         print(f"第 {count} 次调用")
#         return func(*args, **kwargs)
#
#     return wrapper
#
# def add_sign(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         result = func(*args, **kwargs)
#         return str(result) + " --- 来自Python"
#
#     return wrapper
#
# @count_calls
# @add_sign
# def greet(name):
#     return f"你好，{name}"
#
# print(greet("小明"))
# print(greet("小红"))

