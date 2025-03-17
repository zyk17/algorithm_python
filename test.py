## 读取输入
# n = int(sys.stdin.readline().strip())
## 输出结果
# sys.stdout.write(str(n) + '\n')


import numpy as np
visited = np.full((1, 2, 3), False, dtype=bool)
visited[(0, 1, 2)] = True
print(visited)
