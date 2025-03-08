import random
import sys

## 读取输入
# n = int(sys.stdin.readline().strip())
## 输出结果
# sys.stdout.write(str(n) + '\n')

arr = [1, 2, 3, 4, 5]
arr2 = arr + [1]
print(id(arr) == id(arr2))
print(arr, arr2)
