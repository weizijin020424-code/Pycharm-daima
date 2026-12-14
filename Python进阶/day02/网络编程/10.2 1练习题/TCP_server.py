import socket
import time

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind(("0.0.0.0", 8888))
server_socket.listen(1)
print("服务器已启动，等待客户的连接")

client_socket = None

try:
    client_socket, addr = server_socket.accept()
    print(f'客户端已连接{addr}')

    while True:
        print(f'开始接收客户端{addr}的消息')
        data = client_socket.recv(1024)
        if not data:
            print("客户端已断开")
            break

        say = data.decode("utf-8").strip()
        print("收到:", say)

        if say in ("q", "结束", "退出"):
            client_socket.sendall("再见".encode("utf-8"))
            break
        elif say == "你好":
            speak = "你好呀！"
        elif say == "天气":
            speak = "今天晴天！"
        elif say == "时间":
            speak = time.strftime("%Y-%m-%d %H:%M:%S")
        else:
            speak = "我不明白"

        client_socket.sendall(speak.encode("utf-8"))

finally:
    if client_socket is not None:
        client_socket.close()
    server_socket.close()