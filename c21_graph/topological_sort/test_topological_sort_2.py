import sys
from collections import defaultdict

n, m = map(int, input().split())
n += 1
# graph =defaultdict(list)
graph =[[] for _ in range(n)]
indegrees = [0 for _ in range(n)]
for line in sys.stdin:
    u, v = map(int, line.split())
    graph[u].append(v)
    indegrees[v] += 1

q = [0] * n
l, r = 0, 0
for i, indegree in enumerate(indegrees):
    if indegree == 0:
        q[r] = i
        r += 1
while l < r:
    u = q[l]
    l += 1
    for v in graph[u]:
        indegrees[v] -= 1
        if indegrees[v] == 0:
            q[r] = v
            r += 1
if l == n:
    print(*q[1:], sep=' ')
else:
    print(-1)
