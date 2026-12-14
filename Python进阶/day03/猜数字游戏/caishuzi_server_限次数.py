import socket, random, threading, time, sys
from concurrent.futures import ThreadPoolExecutor

print_lock = threading.Lock()

# 全局战绩统计: name -> 胜场数
results = {}
results_lock = threading.Lock()

# 在线客户端跟踪: addr -> 玩家名
online = {}
online_lock = threading.Lock()

# 服务器关闭事件（手动输入 '0' 或空闲超时触发）
shutdown_event = threading.Event()
idle_wait = 60   # 无玩家在线时等待的秒数


def safe_print(*args):
    with print_lock:
        print(*args)

def print_ranking():
    """服务器结束后打印所有玩家的最终排行榜"""
    with results_lock:
        if not results:
            print("没有游玩记录")
            return
        print("\n===== 服务器关闭，最终排行榜（按胜场数） =====")
        for i, (nm, ws) in enumerate(sorted(results.items(), key=lambda x: -x[1]), 1):
            print(f"{i}. {nm}  胜利 {ws} 次")
        best = max(results.values())
        winners = [nm for nm, ws in results.items() if ws == best]
        print("最终获胜者: " + ", ".join(winners))
        print("===========================================")

def handle_client(conn, addr):
    display_name = str(addr)   # 名称没拿到前先用地址标识
    try:
        with online_lock:
            online[addr] = "待命名"
        conn.sendall("输入你的姓名:".encode())
        name = conn.recv(1024).decode().strip()
        display_name = name if name else str(addr)
        with online_lock:
            online[addr] = display_name   # 把玩家名称同步到服务器信息

        win = 0
        lose = 0
        max_rounds = 3   # 每人限定玩3局

        for round_no in range(1, max_rounds + 1):
            secret = random.randint(1, 10)
            safe_print(f"[玩家 {display_name}] 本局答案: {secret}")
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
            else:
                lose += 1

            # 玩满3局后强制结束
            if round_no == max_rounds:
                conn.sendall(f"你已经玩满{max_rounds}局，本局结束\n".encode())
                break

            if won:
                conn.sendall(f"第{round_no}局胜利。是否继续?(y/n):".encode())
            else:
                conn.sendall(f"第{round_no}局次数用完，答案是{secret}。是否继续?(y/n):".encode())

            ans = conn.recv(1024).decode().strip().lower()
            while ans not in('y','n'):
                conn.sendall("只能输入 y 或 n：".encode())
                ans = conn.recv(1024).decode().strip().lower()
            if ans == 'n':
                conn.sendall("好的下次见\n".encode())
                break

        # 记录到全局战绩，用于最后排名
        with results_lock:
            results[display_name] = win

        result = f"=== {display_name} 的战绩 ===\n局数: {win + lose}\n胜利: {win}\n失败: {lose}\n"
        safe_print(result)
        try:
            conn.sendall(result.encode())
        except Exception:  #不影响
            pass
    finally:
        with online_lock:
            online.pop(addr, None)   # 断开后从在线列表移除
        conn.close()
        safe_print(f"[玩家 {display_name}] 连接已关闭")


def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(('127.0.0.1', 6666))
    s.listen(5)
    s.settimeout(1.0)   # 让 accept 周期性超时，便于检测结束指令与空闲
    print("等待连接...（服务器端输入 '0' 可结束进程）")

    executor = ThreadPoolExecutor(max_workers=10)

    # 监听服务器端手动输入 '0' 结束进程
    def listen_stdin():
        try:
            while not shutdown_event.is_set():
                line = sys.stdin.readline()
                if not line:
                    break
                if line.strip() == '0':
                    print("收到结束指令 '0'，正在关闭服务器...")
                    shutdown_event.set()
                    break
        except Exception:
            pass
    threading.Thread(target=listen_stdin, daemon=True).start()

    empty_since = None
    notified_seconds = set()   # 已通知过的剩余秒数，避免重复打印
    try:
        while not shutdown_event.is_set():
            conn = None
            try:
                conn, addr = s.accept()
            except socket.timeout:
                pass

            if conn is not None:
                with online_lock:
                    online[addr] = "待命名"
                executor.submit(handle_client, conn, addr)
                empty_since = None

            # 空闲检测：当前无在线玩家且持续 idle_wait 秒无人加入则自动结束
            with online_lock:
                online_num = len(online)
            if online_num == 0:
                if empty_since is None:
                    empty_since = time.time()
                else:
                    waited = time.time() - empty_since
                    if waited >= idle_wait:
                        print(f"连续 {idle_wait} 秒无玩家在线，自动关闭服务器")
                        shutdown_event.set()
                    else:
                        remaining = idle_wait - int(waited)
                        if remaining > 0 and remaining % 5 == 0 and remaining not in notified_seconds:
                            print(f"因暂时没有玩家加入，服务器还有 {remaining} 秒关闭")
                            notified_seconds.add(remaining)
            else:
                empty_since = None
                notified_seconds.clear()   # 有玩家加入时重置通知记录
    except KeyboardInterrupt:
        print("服务器被手动关闭")
    except Exception as e:
        print(f"服务器运行异常: {e}")
    finally:
        shutdown_event.set()   # 通知 stdin 线程结束
        try:
            s.close()
        except Exception:
            pass
        executor.shutdown(wait=False)
        print("服务器已关闭")
        print_ranking()


if __name__ == "__main__":
    main()