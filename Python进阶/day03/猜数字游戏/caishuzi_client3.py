import socket
c = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
c.connect(('127.0.0.1', 6666))
while True:
    data = c.recv(1024)
    if not data:
        break
    text = data.decode()
    print(text, end='')
    # if "姓名" in text or "input:" in text or "是否继续" in text:
    # 服务器提示以冒号结尾 = 等待输入，此时客户端才发送；其它提示只展示不发送
    if text.rstrip().endswith(':') or text.rstrip().endswith('：'):
        c.sendall(input().encode())