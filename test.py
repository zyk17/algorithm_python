## 读取输入
# n = int(sys.stdin.readline().strip())
## 输出结果
# sys.stdout.write(str(n) + '\n')
import collections
import numpy as np

visited = np.full((3, 3), False, dtype=bool)
visited[:,0] = True
visited[:,-1] = True
visited[0,:] = True
visited[-1,:] = True
print(visited)
print(visited[1,1], visited[1][1])