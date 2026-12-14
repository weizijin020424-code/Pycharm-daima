# # 1. 写一个程序，主进程往队列里放入5个数字（1-5），启动一个子进程从队列中取出并打印这些数字的平方。
# import multiprocessing
#
# def worker(q):
#     while not q.empty():
#         n = q.get()
#         print(n, "的平方是", n ** 2)
#
# if __name__ == "__main__":
#     q = multiprocessing.Queue()
#
#     for i in range(1, 6):
#         q.put(i)
#
#     p = multiprocessing.Process(target=worker, args=(q,))
#     p.start()
#     p.join()

# # 2.父进程循环从标准输入读一行，通过"父→子"管道发送给子进程。
# # 子进程收到字符串后，转换为大写，再通过"子→父"管道回送。
# # 父进程接收并打印子进程的回复。
# # 输入 "quit" 时：
# # 父进程把 "quit" 发给子进程；
# # 子进程收到后退出；
# # 父进程 join() 回收子进程后结束。
# # 3.创建3个子进程，每个进程往共享字典中添加键值对：{进程ID: 进程ID的平方}。主进程打印最终的字典。
# import multiprocessing
#
# def work(conn1,conn2):
#     while True:
#         s = conn1.recv()
#
#         if s == "quit":
#             break
#
#         conn2.send(s.upper())
#
#     conn1.close()
#     conn2.close()
#
# if __name__=="__main__":
#     parent_conn1, work_conn1 = multiprocessing.Pipe()
#     parent_conn2, work_conn2 = multiprocessing.Pipe()
#
#     p = multiprocessing.Process(
#         target=work,
#         args=(work_conn1, work_conn2)
#     )
#     p.start()
#
#     while True:
#         s = input("请输入内容：")
#         parent_conn1.send(s)
#
#         if s == "quit":
#             break
#
#         result = parent_conn2.recv()
#         print("子进程回复：", result)
#
#     p.join()
#
#     parent_conn1.close()
#     parent_conn2.close()

# # 3.创建3个子进程，每个进程往共享字典中添加键值对：{进程ID: 进程ID的平方}。主进程打印最终的字典。
# import multiprocessing
# import os
#
# def work_new(d):
#     pid = os.getpid()
#     d[pid] = pid**2
#
# if __name__ == '__main__':
#     with multiprocessing.Manager() as manager:
#         d = manager.dict()
#
#         processes = []
#
#         for _ in range(3):
#             p = multiprocessing.Process(target=work_new,args=(d,))
#             p.start()
#             processes.append(p)
#
#         for p in processes:
#             p.join()
#
#         print(dict(d))

# # 写一个程序，使用进程池计算 1 到 20 的平方。
# # 要求：
# # 使用 map() 方法
# # 进程池大小为 4
# # 打印结果列表
# import multiprocessing
#
# def square(n):
#     return n ** 2
#
# if __name__ == "__main__":
#     with multiprocessing.Pool(4) as pool:
#         result = pool.map(square, range(1, 21))
#
#     print(result)

# # 写一个程序，使用进程池计算多个长方形的面积。
# # 要求：
# # 使用 starmap() 方法
# # 进程池大小为 3
# # 长方形数据：[(2, 3), (4, 5), (6, 7), (8, 9), (10, 11)]
# # 打印每个长方形的面积
# import multiprocessing
#
# def area(length, width):
#     return length * width
#
# if __name__ == "__main__":
#     rectangles = [(2, 3), (4, 5), (6, 7), (8, 9), (10, 11)]
#
#     with multiprocessing.Pool(3) as pool:
#         results = pool.starmap(area, rectangles)
#
#     for rectangle, result in zip(rectangles, results):
#         print(f"长方形 {rectangle} 的面积是：{result}")

# # 写一个程序，完成以下功能：
# # 使用 map() 计算 1 到 10 的立方
# # 使用 apply_async() 同时计算 (10 + 5) 和 (10 * 5)
# # 打印所有结果
# import multiprocessing
#
# def cube(n):
#     return n ** 3
#
# def add(a, b):
#     return a + b
#
# def multiply(a, b):
#     return a * b
#
# if __name__ == "__main__":
#     with multiprocessing.Pool(3) as pool:
#         cubes = pool.map(cube, range(1, 11))
#
#         add_result = pool.apply_async(add, (10, 5))
#         mul_result = pool.apply_async(multiply, (10, 5))
#
#         print("立方结果：", cubes)
#         print("10 + 5 =", add_result.get())
#         print("10 * 5 =", mul_result.get())

# 练习 6：进程池处理文件
# 目标：实战文件并行处理。
import multiprocessing
import os

# 计算一个文件中所有数字的和
def sum_file(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return path, sum(int(line) for line in f)
    except Exception as e:
        print(f"处理文件失败：{path}，原因：{e}")
        return path, 0

if __name__ == "__main__":
    # 1. 生成 10 个文本文件
    os.makedirs("data", exist_ok=True)
    paths = []

    for i in range(10):
        path = f"data/{i}.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write("1\n2\n3\n4\n5\n")
        paths.append(path)

    # 2. 使用进程池并行计算
    with multiprocessing.Pool(4) as pool:
        results = pool.map(sum_file, paths)

    # 3. 汇总结果
    total = 0
    for path, result in results:
        print(path, "数字之和：", result)
        total += result

    print("所有文件总和：", total)




import multiprocessing
import random

def create_file(file_path):
    """生成文件：每行一个随机数字"""
    with open(file_path, "w", encoding="utf-8") as f:
        for _ in range(10):
            f.write(f"{random.randint(1, 99)}\n")

def calc_sum(file_path):
    """读取文件，计算数字总和，返回 (路径, 和)"""
    total = 0
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                num = int(line.strip())
                total += num
        return (file_path, total)
    except Exception as e:
        print(f"【{file_path}】读取异常：{e}")
        return (file_path, 0)

if __name__ == '__main__':
    # 1. 准备10个文件名
    file_list = [f"{i}.txt" for i in range(1, 11)]

    # 生成10个文件
    with multiprocessing.Pool(4) as pool:
        pool.map(create_file, file_list)

    # 并行计算每个文件的和
    with multiprocessing.Pool(4) as pool:
        result = pool.map(calc_sum, file_list)

    # 打印单个文件结果 + 全部汇总总和
    all_total = 0
    for fname, s in result:
        print(f"{fname} 求和 = {s}")
        all_total += s
    print(f"\n✅ 所有文件数字汇总总和：{all_total}")