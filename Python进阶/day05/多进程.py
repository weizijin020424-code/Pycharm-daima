"""
queue 队列 多进程单向通信
Pipe 管道 多进程双向通信
"""


import multiprocessing
import time
import os

def func1(conn):
    pid = os.getpid()
    conn.send(pid)

def func2(conn):
    data = conn.recv()
    print(data)

if __name__ == '__main__':
    # 前面只能收，后面只能发
    father_conn, son_conn = multiprocessing.Pipe()
    father_conn2, son_conn2 = multiprocessing.Pipe()
    p1 = multiprocessing.Process(target=func1, args=(son_conn, ))
    p2 = multiprocessing.Process(target=func2, args=(son_conn2, ))

    p1.start()
    p2.start()

    data = father_conn.recv()
    father_conn2.send(data)

    p1.join()
    p2.join()

    print('运行结束')

