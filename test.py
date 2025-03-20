## 读取输入
# n = int(sys.stdin.readline().strip())
## 输出结果
# sys.stdout.write(str(n) + '\n')
from collections import Counter


dp = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

result =  max(max(row) for row in dp)
print(result)