# # 给定若干时间区间，如 [(1,3), (6,8), (2,4), (7,9)]，合并重叠区间，
# # 返回 [(1,4), (6,9)]
# inters = [(1,3),(2,4),(6,8),(7,9)]
# new_inter = sorted(inters,key=lambda x:x[0])
# merge = [list(new_inter[0])]
# for start,end in new_inter[1:]:
#     if start < merge[-1][1]:
#         merge[-1][1] = max(end,merge[-1][1])
#     else:
#         merge.append([start,end])
# merge=[tuple(i) for i in merge]
# print(merge)
# # 另一种写法
# lis = [(1, 3), (6, 8), (2, 4), (7, 9)]
# soer = sorted(lis, key=lambda i: i[1])
# # 排序后：[(1,3), (2,4), (6,8), (7,9)]
# new_lis = []
# tup = soer[0]                      # 当前正在合并的区间，先放第一个
# for i in range(1, len(soer)):
#     if soer[i][0] <= tup[1]:       # 下一个的起点 <= 当前的终点 → 有重叠
#         tup = (tup[0], max(tup[1], soer[i][1]))   # 合并：起点不变，终点取更大
#     else:
#         new_lis.append(tup)        # 不重叠 → 当前区间定型，存起来
#         tup = soer[i]              # 开启新区间
# new_lis.append(tup)                # ⚠️ 循环结束后最后一个区间还在手里，别忘了存
# print(new_lis)                     # [(1, 4), (6, 9)]

# 将一个长为n的数组循环右移 k 位。
# 如:[1, 2, 3, 4, 5], k = 2;   输出: [4, 5, 1, 2, 3]
# 用原地修改和不原地修改两种方式尝试实现