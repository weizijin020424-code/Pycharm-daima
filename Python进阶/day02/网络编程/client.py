import socket
# 设置通信协议 TCP
client_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
# 设置端口复用
client_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, True)
# 连接服务器
client_socket.connect(('127.0.0.1', 8000))

message = '你好服务器'
client_socket.send(message.encode('utf-8'))
response_data = client_socket.recv(1024)
print(f"收到服务端的回复: {response_data.decode('utf-8')}")
client_socket.close()



# # TCP 客户端最简示例
# import socket
# client=socket.socket()
# client.connect(('127.0.0.1',8000))
#
# client.sendall('服务器你好，这是一条测试信息'.encode('utf-8'))
# response=client.recv(1024)
# print(response.decode('utf-8'))
# client.close()