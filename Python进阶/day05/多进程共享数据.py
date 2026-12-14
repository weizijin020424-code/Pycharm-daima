import multiprocessing

def func1(num,lock):
    with lock:
        for _ in range(1000):
            num.value += 1
def func2(array,lock):
    with lock:
        array[0] = 10

def func3(dict1,list1,space,lock):
    with lock:
        dict1['name'] = 'py'
        list1.append('aa')
        space.dict = {'age':18,'sex':'男'}

if __name__ == '__main__':
    num = multiprocessing.Value('i',0)
    #长度不能变，只能修改数字
    array = multiprocessing.Array('i',[1,2,3,4,5])
    manager = multiprocessing.Manager()
    share_dict1 = manager.dict({'age':18})
    share_list = manager.list(['bb'])
    space= manager.Namespace()
    #多进程的锁，与线程不同
    lock = multiprocessing.Lock()
    p1 = multiprocessing.Process(target=func1,args=(num,lock))
    p2 = multiprocessing.Process(target=func2,args=(array,lock))
    p3 = multiprocessing.Process(target=func3, args=(share_dict1,share_list,space,lock))

    p1.start()
    p2.start()
    p3.start()

    p1.join()
    p2.join()
    p3.join()

    print(num.value)
    print(array[:])
    print(share_dict1)
    print(share_list)
    print(space.dict)
