## 读取输入
# n = int(sys.stdin.readline().strip())
## 输出结果
# sys.stdout.write(str(n) + '\n')
import numpy as np

n = 10
diag_idx = np.diag_indices(n)
print(diag_idx)
print(diag_idx[1] + 1)