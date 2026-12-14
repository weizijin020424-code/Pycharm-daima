"""
单个函数，单个参数  .map()  阻塞  结果自动打包成列表
单个函数，多个参数  .starmap()  阻塞  结果自动打包成列表
多个函数，多个参数  .apply()  不阻塞  结果通过.get()获取
"""
from multiprocessing import Pool


def func1(num):
    return num * 2


def func2(num1, num2):
    return num1 + num2


if __name__ == '__main__':
    with Pool(processes=4) as pool:
        result = pool.map(func1, [1, 2, 3, 4, 5, 6, 7])
        result2 = pool.starmap(func2, [(1, 2), (3, 4), (5, 6), (7, 8)])
        result3 = pool.apply_async(func1, args=(10,))
        result4 = pool.apply_async(func2, args=(10, 10))

        print(result)
        print(result2)
        print(result3.get())
        print(result4.get())