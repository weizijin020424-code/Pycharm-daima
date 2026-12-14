"""
迭代器：类似指针，for循环的本质，获取迭代器，遍历
生成器：帮助我们生成一些数据，并没有实际存在，在我们需要的时候一个一个拿给我们
所有生成器都是迭代器

"""

list1 = [i for i in range(10)]
list2 = (i for i in range(10))
for num in list2:
    print(num)

def nums():
    for i in range(10):
        if i % 2 == 0:
            yield i

num = nums()
try:
    for _ in range(100):
        print(next(num))
except StopIteration:
    print('数据已取完')