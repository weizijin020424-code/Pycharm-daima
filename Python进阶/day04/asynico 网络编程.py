"""
asynico  协程:基于selectors封装的进阶版框架
异步非阻塞
"""

import asyncio
from datetime import datetime

# ============================================================
# 【协程函数定义】
# async def 表示这是一个"协程函数"(coroutine function)。
# 调用它不会立即执行函数体，而是返回一个协程对象(coroutine object)，
# 必须交给事件循环(通过 await / asyncio.run / create_task 等)去"驱动"它执行。
#
# 这里这个协程是"每个客户端连接对应一个"的处理函数：
# 每当有新客户端连上 8080 端口，事件循环就会自动调用一次 handle_client，
# 并传给它一对 (reader, writer) —— 相当于这个连接的"读端"和"写端"。
# 多个客户端同时在线时，就是多个 handle_client 协程"并发"运行
# （注意是单线程内的并发/协作式调度，不是多线程）。
# ============================================================
async def handle_client(reader, writer):
    # reader: asyncio.StreamReader  —— 从这里 await reader.read(n) 读取对端发来的字节
    # writer: asyncio.StreamWriter  —— 往这里 writer.write(...) 写入要发给对端的字节

    # get_extra_info('peername')：向底层 transport/socket 询问"对端地址"。
    #   - 对于 TCP，'peername' 一般返回 (ip, port) 元组，例如 ('127.0.0.1', 52341)
    #   - 如果拿不到（比如连接已异常关闭），可能返回 None
    # 这只是"查询附加信息"的通用接口，'peername' 是约定的键名(key)，
    # 换成 'sockname' 就能拿到"本端地址"。
    addr = writer.get_extra_info('peername')
    print(f'客户端{addr}已连接')

    # 用 try/except 包住整个通信循环：
    # 网络编程里对端随时可能异常断开（拔网线、进程被杀、RST 包等），
    # 一旦底层抛异常（如 ConnectionResetError），如果不捕获，
    # 这个协程会带着异常结束——异常只是这个任务结束，不会拖垮服务器，
    # 但我们希望打印日志并主动清理连接，所以这里接住它。
    # 注意：这里写的是"裸 except"，会吞掉所有异常（包括 KeyboardInterrupt 之外的
    # 编程错误如 NameError），实际项目里建议写成 except Exception as e: 并打印 e。
    try:
        # ====================================================
        # 【消息循环】一个连接上可以来多条消息，所以用 while True 一直读
        # ====================================================
        while True:
            # await 的关键作用：把控制权"让"回事件循环。
            #   - 如果此时没有数据可读，当前协程会被"挂起"，事件循环转去处理其他客户端；
            #   - 一旦这个 socket 上有数据到达，事件循环会唤醒本协程继续往下走。
            # 这就是 asyncio 能用一个线程服务多个连接的核心。
            # read(1024)：最多读 1024 字节，返回 bytes。
            #   - 返回空 bytes b'' 表示对端已关闭连接（EOF），这是"正常断开"的信号。
            #   - 注意 TCP 是"字节流"，没有消息边界：一次 read 不保证读到完整一条消息，
            #     可能半条、也可能两条粘在一起。这里示例代码简化处理（按单次 read 当一条消息）。
            data = await reader.read(1024)
            if not data:
                # b'' 是 falsy，所以 not data 为 True，说明客户端正常关闭了连接
                print(f'客户端{addr}已断开')
                break   # 跳出 while，进入 finally 之外的收尾（本代码收尾放在函数末尾）

            # 业务逻辑：把收到的字节按 utf-8 解码成字符串
            # （解码也可能抛异常，例如对方发来非法 utf-8 字节，会被外层 except 接住）
            message = data.decode('utf-8')
            print(f'获取到客户端{addr}消息：{message}')

            # 根据消息内容决定回复内容 —— 一个最简的"命令-响应"式协议
            if message == '你好':
                response = '你好呀'
            elif message == '天气':
                response = '今天阴天'
            elif message == '日期':
                # strftime 把当前时间格式化成字符串，例如 '2025-01-01 12:00:00'
                response = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            elif message == '结束':
                response = '再见'
                # 先回复"再见"，再断开
                writer.write(response.encode('utf-8'))
                # drain()：把缓冲区里的数据真正"冲刷"出去，并等待发送缓冲不拥堵。
                # write() 只是把数据放进缓冲区，是同步不阻塞的；
                # drain() 才是 await 点，如果发送缓冲满了，会在这里挂起等待可写。
                await writer.drain()
                print(f'客户端{addr}主动断开连接')
                break   # 跳出循环，不再处理后续消息
            else:
                response = '不明白你的意思'

            # 把回复字符串编码成字节写回客户端（同样只是进缓冲区）
            writer.write(response.encode('utf-8'))
            # 冲刷缓冲区，确保数据真正发出去
            await writer.drain()

    except:
        # 捕获通信过程中的异常（对端异常断开、解码失败等）
        print(f'客户端{addr}异常断开')
        # 主动关闭写端，释放底层 socket 资源
        writer.close()
        # 更严谨的写法是：
        #   writer.close()
        #   await writer.wait_closed()   # 等关闭真正完成，避免资源泄漏告警
        # 另外，正常走完 while（break 出来）时这里并不会 close，
        # 连接是由 GC 回收 writer 时关闭的；生产代码建议在函数末尾统一 close。
        # 补充：这里用裸 except 会吞掉所有异常，调试时看不到真正的错误，
        # 建议改成 except Exception as e: print(..., e)


# ============================================================
# 【主协程】
# ============================================================
async def main():
    # asyncio.start_server 是一个"工厂式"的异步函数：
    #   - 它创建并监听一个 TCP socket（绑定 localhost:8080）；
    #   - 每来一个新连接，就自动创建一个 handle_client 协程任务；
    #   - 返回一个 asyncio.Server 对象，用来控制/关闭这个服务器。
    # 参数：
    #   handle_client —— 连接回调（client_connected_cb），签名固定为 (reader, writer)
    #   'localhost'   —— 监听地址（只接受本机连接；要对外就写 '0.0.0.0'）
    #   8080          —— 监听端口
    # 这里 await 的是"创建好服务器"这一步，不是"开始接受连接"。
    server = await asyncio.start_server(handle_client, 'localhost', 8080)
    print('asyncio服务器启动 监控8080端口')

    # async with server: 使用异步上下文管理器，
    # 进入时拿到 server 本身（也可以不写 as），退出时会自动关闭服务器(server.close())。
    # 这保证即使下面出错，服务器资源也会被清理。
    async with server:
        # serve_forever()：真正开始"一直运行、接受连接"的循环，
        # 它会一直 await 下去（本质上是个不会自己结束的协程）。
        # 没有它，main() 执行完就结束了，asyncio.run 会直接退出，服务器就停了。
        await server.serve_forever()


# ============================================================
# 【脚本入口】
# ============================================================
if __name__ == '__main__':
    # 仅当本文件被"直接运行"时执行（被 import 时不执行）。
    # asyncio.run(main()) 做的事：
    #   1) 创建一个新的事件循环(event loop)；
    #   2) 把 main() 协程放进去运行直到它结束；
    #   3) 结束后关闭事件循环、清理挂起的任务。
    # 这是 Python 3.7+ 启动异步程序的推荐入口。
    asyncio.run(main())



















