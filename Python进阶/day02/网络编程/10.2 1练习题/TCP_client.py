import socket

c = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
c.connect(("127.0.0.1", 8888))

try:
    while True:
        say = input("输入: ").strip()

        if say == "":
            continue

        c.sendall(say.encode("utf-8"))

        data = c.recv(1024)
        if not data:
            print("服务器已断开连接")
            break

        print("回复:", data.decode("utf-8"))

        if say in ("q", "结束", "退出"):
            break

finally:
    c.close()