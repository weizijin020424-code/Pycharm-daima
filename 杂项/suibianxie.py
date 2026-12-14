from multiprocessing import Process

number = 0

def change_number():
    global number
    number = 100
    print("子进程中的 number：", number)

if __name__ == "__main__":
    p = Process(target=change_number)
    p.start()
    p.join()

    print("主进程中的 number：", number)