import random
import sys
from collections import Counter

## 读取输入
# n = int(sys.stdin.readline().strip())
## 输出结果
# sys.stdout.write(str(n) + '\n')

# a = ord('a')
# b = ord('b')
# print(b - a)
# print(chr(97))

counter = Counter({'z': 2, 't': 5, "a": 3, "b": 2, "c": 1, "d": 0})
print(counter)
# s = [k + str(counter[k])for k in sorted(counter.keys())]
# print(''.join(s))
ans = Counter({key: item * 2 for key, item in counter.items()})
print(ans)
