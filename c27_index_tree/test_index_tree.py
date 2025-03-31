class IndexTree():
    def __init__(self, size = 32):
        self.tree = [0] * (size + 1)
        self.N = size

    def add(self, i, v):
        while i <= self.N:
            self.tree[i] += v
            i += i & -i

    def find(self, i):
        res = 0
        while i > 0:
            res += self.tree[i]
            i -= i & -i
        return res

    def range(self, l, r):
        return self.find(r) - self.find(l - 1)

import sys

lines = sys.stdin.readlines()
n, m = map(int, lines[0].split())
tree = IndexTree(n)
res = ''
for i, v in enumerate(map(int, lines[1].split())):
    tree.add(i+1, v)
for line in lines[2:]:
    op, a, b = map(int, line.split())
    if op == 1:
        tree.add(a, b)
    else:
        res += '\n' + str(tree.range(a, b))
res = res[1:] if res else ''
sys.stdout.write(res)