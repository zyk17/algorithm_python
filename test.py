## 读取输入
# n = int(sys.stdin.readline().strip())
## 输出结果
# sys.stdout.write(str(n) + '\n')


import numpy as np

a = np.full(10, np.inf)
b = a.copy()
b[0] = 1
print(a, b)
print(type(a), type(b))