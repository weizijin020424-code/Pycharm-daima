import socket, random

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(('127.0.0.1', 6666))
s.listen(5)
print("等待连接...")

conn, _ = s.accept()

conn.sendall("输入你的姓名:".encode())
name = conn.recv(1024).decode().strip()

win = 0
lose = 0

while True:
    secret = random.randint(1, 10)
    print("本局答案:", secret)
    chances = 3
    won = False
    disconnected = False

    while chances > 0:
        conn.sendall(b"input:")
        text = conn.recv(1024).decode().strip()
        if not text:
            disconnected = True
            break
        if not text.isdigit():
            conn.sendall("输入的不是数字\n".encode())   # 不扣次数
            continue
        chances -= 1
        g = int(text)
        if g == secret:
            conn.sendall("恭喜你猜对了\n".encode())
            won = True
            break
        if chances > 0:                              # 还有机会才告诉剩几次
            if g > secret:
                conn.sendall(f"猜大了，还剩{chances}次机会\n".encode())
            else:
                conn.sendall(f"猜小了，还剩{chances}次机会\n".encode())

    if disconnected:
        break

    if won:
        win += 1
        conn.sendall("是否继续?(y/n):".encode())
    else:
        lose += 1
        conn.sendall(f"次数用完，答案是{secret}，是否继续?(y/n):".encode())

    ans = conn.recv(1024).decode().strip()
    if ans.lower() != 'y':
        conn.sendall("好的下次见\n".encode())
        break

result = f"=== {name} 的战绩 ===\n胜利: {win}\n失败: {lose}\n"
print(result)
try:
    conn.sendall(result.encode())
except Exception:  #不影响
    pass

conn.close()
s.close()
print("服务器已关闭")