import  socket
# 设置通信协议 TCP
server_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
# 设置端口复用
server_socket.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,True)
# 绑定ip和端口
server_socket.bind(('localhost',8000))
# 开始监听
server_socket.listen(5)

while True:
    print('等待客户端连接')
    client_socket, addr = server_socket.accept()
    print(f'连接客户端{addr}')
    print('开始接收数据')
    data = client_socket.recv(1024)
    if not data:
        print('未接收到消息，断开连接')
    message = data.decode('utf-8')
    print(f'接收到{addr}消息：{message}')
    response = '已经收到您的消息'
    client_socket.send(response.encode('utf-8'))
    client_socket.close()