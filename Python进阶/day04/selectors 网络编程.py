"""
selectors：对底层i/o多路复用的封装
核心 API：DefaultSelector() / register() / select()

设置监听套接字开始监听 把监听套接字注册进selectors
当有客户端来的时候 调用accept方法获取conn套接字 将conn套接字注册进selectors
开始通信 通信结束后要把conn取消注册并且关闭
当有新的客户端来的时候 重复上述过程
如果需要关闭服务器 先把监听套接字取消注册再关闭
整个过程只有一个线程 有新客户端来了 或者 有通信 就工作 其他时候就休息
如果多个客户端同时通信 那就处理完一个处理下一个(排队机制)
"""
import selectors          # I/O 多路复用模块，用来"同时监听多个 socket"
import socket             # 网络通信基础模块
from datetime import datetime  # 获取当前日期时间


# ============================================================
# 【1】创建全局选择器
# ============================================================
# DefaultSelector() 会根据当前操作系统自动选择最优的实现：
#   - Linux  → epoll
#   - macOS  → kqueue
#   - Windows→ select
# 你不用关心底层用什么，API 完全一致。
#
# 选择器（Selector）本质上是一个"事件登记表"：
#   "我把这些 socket 交给你，帮我盯着它们，谁有动静就通知我"
sel = selectors.DefaultSelector()


# ============================================================
# 【2】处理"新客户端连接"的回调
# ============================================================
def accept_new(listen_sock):
    # 有事件（EVENT_READ）时，listen_sock 的"可读"含义是：
    #   "有新的客户端来连接了，可以 accept 了"
    # accept() 会拿到客户端的"通信套接字 conn"和它的地址 addr
    conn, addr = listen_sock.accept()
    print(f'客户端{addr}已连接')

    # 【关键】把 conn 设置为非阻塞。
    # 因为我们用的是事件驱动模型，不能在某一个连接上"卡住"。
    # 如果设置阻塞，后面 recv 时如果没有数据就会卡死，
    # 导致其他客户端的事件无法被处理。
    conn.setblocking(False)

    # 【核心】把这个新连接的 conn 注册进选择器：
    #   - conn: 要监听的 socket
    #   - EVENT_READ: 只关心"它有没有数据可读"
    #   - data=addr: 把客户端地址"顺带"存起来，
    #       后面 select() 返回时可以从 key.data 取出这个 addr，
    #       用来区分"是哪个客户端"和"是不是新连接"。
    #
    # 注意：这里 data 存入 addr（非 None），
    #       而服务器 socket 注册时 data=None，
    #       后面正是靠 data 是否为 None 来区分"新连接"和"老连接"。
    sel.register(conn, selectors.EVENT_READ, data=addr)


# ============================================================
# 【3】处理"已连接客户端"的读写业务
# ============================================================
def handle_read(conn, addr):
    try:
        # 因为 conn 是非阻塞的，recv 有数据就返回，
        # 没数据会抛 BlockingIOError（一般不会走到这，
        # 因为选择器已经告诉我们"可读了"才通知我们）
        data = conn.recv(1024)

        # 收到空数据 ⇒ 对端已关闭连接（TCP 的正常断开方式）
        if not data:
            print(f'客户端{addr}断开连接')
            sel.unregister(conn)   # 从选择器中摘掉它，不再监听
            conn.close()           # 关闭底层 socket 释放资源
            return

        # ------- 业务逻辑：解析请求、生成响应 -------
        message = data.decode('utf-8')
        print(f'接收到客户端{addr}消息：{message}')

        if message == '你好':
            response = '你好呀'
        elif message == '天气':
            response = '今天阴天'
        elif message == '日期':
            response = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        elif message == '结束':
            # 业务上主动结束：先回消息，再断开
            response = '再见'
            conn.send(response.encode('utf-8'))
            print(f'客户端{addr}主动断开连接')
            sel.unregister(conn)
            conn.close()
            return
        else:
            response = '我不懂你的意思'

        # 把响应发回给客户端
        conn.send(response.encode('utf-8'))

    except (ConnectionResetError, OSError):
        # 客户端异常断开（比如强杀进程），recv/send 会抛异常
        print(f'客户端{addr}连接异常')
        sel.unregister(conn)
        conn.close()


# ============================================================
# 【4】主函数：创建监听 socket、注册它、启动事件循环
# ============================================================
def main():
    # 创建 TCP 监听套接字
    listen_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # SO_REUSEADDR：允许服务器重启后立即复用 8080 端口，
    # 避免 "Address already in use" 的等待问题
    listen_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, True)

    listen_sock.bind(('localhost', 8080))
    listen_sock.listen(128)   # 内核 backlog 队列长度

    # 【关键】服务器监听 socket 也要设为非阻塞！
    # 否则 accept() 可能阻塞，破坏事件循环
    listen_sock.setblocking(False)

    # 【核心】把监听 socket 注册进选择器：
    #   data=None 用来做标记 ⇒ "这个事件代表有新连接要 accept"
    sel.register(listen_sock, selectors.EVENT_READ, data=None)

    print('selectors server on 8080')

    try:
        # ==========================================================
        # 【5】事件循环（Event Loop）—— 整个服务器的"心脏"
        # ==========================================================
        while True:
            # 【核心】sel.select(timeout=-1)：
            #   - 让操作系统帮我们"等待"，直到至少有一个注册的 socket
            #     发生我们关心的事件（这里是 EVENT_READ）为止。
            #   - timeout=-1 表示无限等待（阻塞模式），
            #     只要没事件，这条语句就卡在这里，CPU 占用几乎为 0。
            #   - 一旦有事件发生，立即返回一个"事件列表"。
            #
            # 返回值 events 是一个列表，每个元素是 (key, mask)：
            #   key = SelectorKey 对象，包含：
            #         key.fileobj → 触发事件的那个 socket
            #         key.data    → 我们注册时存入的东西
            #                       （None=服务器 socket，addr=客户端 socket）
            #   mask = 事件的位掩码，比如 EVENT_READ / EVENT_WRITE
            #
            # 简单记忆：谁"活跃"了，select() 就把它放进列表返回给你。
            events = sel.select(timeout=-1)

            for key, mask in events:
                # ---- 情况 A：data 为 None ⇒ 这是"监听 socket"的事 ----
                # 说明有新客户端来连接，先 accept 它，再把它注册进选择器
                if key.data is None:
                    accept_new(key.fileobj)

                # ---- 情况 B：data 不为 None ⇒ 这是"已连接客户端"的事 ----
                # 说明某个客户端发来了数据（或断开），去处理业务
                else:
                    handle_read(key.fileobj, key.data)

    except (ConnectionResetError, OSError):
        # 服务器自身网络异常时的收尾工作
        print('服务器网络异常')
        sel.unregister(listen_sock)   # 摘掉监听 socket
        listen_sock.close()           # 关闭监听 socket
        sel.close()                   # 关闭选择器（释放 epoll/kqueue 句柄）


if __name__ == '__main__':
    main()