import socket

c = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
c.connect(('127.0.0.1', 6666))
while True:
    data = c.recv(1024)
    if not data:
        break
    text = data.decode()
    print(text, end='')
    # 三处需要输入：姓名 / 猜数字 / 是否继续
    if "姓名" in text or "input:" in text or "是否继续" in text:
        c.sendall(input().encode())