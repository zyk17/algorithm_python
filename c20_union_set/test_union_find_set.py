'''
https://www.nowcoder.com/practice/e7ed657974934a30b2010046536a5372
'''
import io
import sys

class UnionFindSet:
    def __init__(self, n):
        self.father = [i for i in range(n + 1)]
    def find(self, i):
        if self.father[i] != i:
            self.father[i] = self.find(self.father[i])
        return self.father[i]
    def is_same_set(self, i, j):
        return self.find(i) == self.find(j)
    def union(self, i, j):
        self.father[self.find(i)] = self.find(j)

class UnionSet2:
    def __init__(self, n):
        # 意思是1 ～ N， 0不算
        self.father = [i for i in range(n + 1)]
        self.size = [1] * (n + 1)

    def find(self, i):
        if i != self.father[i]:
            self.father[i] = self.find(self.father[i])
        return self.father[i]

    def union(self, a, b):
        i, j = self.find(a), self.find(b)
        if i == j:
            return
        if self.size[i] <= self.size[j]:
            self.father[i] = j
            self.size[j] += self.size[i]
        else:
            self.father[j] = i
            self.size[i] += self.size[j]

    def is_same_set(self,a, b):
        return self.find(a) == self.find(b)


N, M = map(int, sys.stdin.readline().split())
union_set = UnionFindSet(N)
buffer = io.StringIO()

for _ in range(M):
    opt, x, y = map(int, sys.stdin.readline().split())
    if opt == 1:
        buffer.write(("Yes" if union_set.is_same_set(x, y) else "No") + '\n')
    else:
        union_set.union(x, y)
sys.stdout.write(buffer.getvalue())