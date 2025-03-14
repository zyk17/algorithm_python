import sys
from collections import deque

n, m = map(int, input().split())
n += 1
table = [[] for _ in range(n)]
indegrees = [0 for _ in range(n)]
for line in sys.stdin:
    u, v = map(int, line.split())
    table[u].append(v)
    indegrees[v] += 1
q = deque()     # 先进先出，比如右进左出
for i, indegree in enumerate(indegrees):
    if indegree == 0:
        q.append(i)
res = []
while q:
    u = q.popleft()
    for v in table[u]:
        indegrees[v] -= 1
        if indegrees[v] == 0:
            q.append(v)
    res.append(u)
if len(res) == n:
    print(*res[1:], sep=' ')
else:
    print(-1)
