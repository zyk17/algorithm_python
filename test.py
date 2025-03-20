## 读取输入
# n = int(sys.stdin.readline().strip())
## 输出结果
# sys.stdout.write(str(n) + '\n')
from collections import Counter

n = 2
a = [[0, 0]] * n
b = [[0, 0] for _ in range(n)]
a[0][0] = 1
b[0][0] = 1
print(a,'\n', b)