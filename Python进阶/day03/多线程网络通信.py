import socket
import threading
import time
from concurrent.futures import ThreadPoolExecutor

def handle_client(client_socket, addr):
    try:
        while True:
            data = client_socket.recv(1024)
            if not data:
                print(f'客户端{addr}已断开')
                break
            message = data.decode('utf-8')
            if message == '你好':
                response = '你好呀'
            elif message == '天气':
                response = '今天下雨'
            elif message == '日期':
                response = time.strftime('%Y-%m-%d %H:%M:%S')
            elif message == '结束':
                response = '再见'
                client_socket.send(response.encode('utf-8'))
                break
            client_socket.send(response.encode('utf-8'))
        client_socket.close()
    except Exception as e:
        print(f'客户端{addr}已断开连接')
    finally:
        if client_socket:
            print(f'客户端{addr}已断开连接')
            client_socket.close()

def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, True)
    server_socket.bind(('localhost', 7777))
    server_socket.listen()
    try:
        pool = ThreadPoolExecutor(max_workers=5)
        with pool:
            while True:
                client_socket, addr = server_socket.accept()
                print(f'客户端{addr}已连接')
                # t = threading.Thread(target=handle_client, args=(client_socket,addr))
                # t.start()
                pool.submit(handle_client, client_socket, addr)
    except Exception as e:
        print(f'服务器发生错误{e}')
    finally:
        server_socket.close()

if __name__ == '__main__':
    main()