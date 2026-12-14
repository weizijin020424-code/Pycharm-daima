# 编写最简单的 TCP 回显（echo）服务器与客户端
import socket

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(('127.0.0.1', 9000))
    s.listen(5)
    print(f'listening on {'127.0.0.1'}:{9000}')
    conn, addr = s.accept()
    with conn:
        print('connected by', addr)
        while True:
            data = conn.recv(1024)
            if not data or data == b'quit':
                break
            conn.sendall(data)

# 题目：
# 写一个程序，使用进程池计算 1 到 20 的平方。
# 要求：
# 使用 map() 方法
# 进程池大小为 4
# 打印结果列表


# 写一个程序，使用进程池计算多个长方形的面积。
# 要求：
# 使用 starmap() 方法
# 进程池大小为 3
# 长方形数据：[(2, 3), (4, 5), (6, 7), (8, 9), (10, 11)]
# 打印每个长方形的面积


# 写一个程序，完成以下功能：
# 使用 map() 计算 1 到 10 的立方
# 使用 apply_async() 同时计算 (10 + 5) 和 (10 * 5)
# 打印所有结果
