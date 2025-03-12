## 读取输入
# n = int(sys.stdin.readline().strip())
## 输出结果
# sys.stdout.write(str(n) + '\n')
import collections

# arr = ['1', '2', '-3', '4', '0', '6', '7', '8', '9']
# # print(list(map(int, arr)))
# # for t in map(int, arr):
# #     print(t)
# transfer = lambda x: 1 if x > 0 else -1 if x < 0 else 0
# arr = list(map(transfer, map(int, arr)))
# print(arr)

from collections import Counter

# 手动设置负数计数
counter1 = Counter()
counter1['a'] = -2
counter1['b'] = 3
print("手动设置负数计数后的 Counter:", counter1)

# 通过减法操作得到负数计数
counter2 = Counter({'a': 3, 'b': 5})
counter3 = Counter({'a': 5, 'b': 2})
result = counter2 - counter3
print("通过减法操作得到的 Counter:", result)

# 若想在减法操作时保留负数计数，可使用 subtract 方法
counter4 = Counter({'a': 3, 'b': 5})
counter5 = Counter({'a': 5, 'b': 2})
counter4.subtract(counter5)
print("使用 subtract 方法后的 Counter:", counter4)