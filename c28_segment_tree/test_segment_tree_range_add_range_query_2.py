class SegmentTree:
    def __init__(self, nums):
        self.n = len(nums)
        self.S = [0] * (4 * self.n)  # 线段树数组大小通常为 4 倍
        self.A = [0] * (4 * self.n)
        self._build(nums, 1, 1, self.n)

    def _build(self, nums, root, l, r):
        if l == r:
            self.S[root] = nums[l - 1]
        else:
            mid = (l + r) >> 1
            self._build(nums, root << 1, l, mid)
            self._build(nums, root << 1 | 1, mid + 1, r)
            self._up(root)
        self.A[root] = 0

    def _up(self, root):
        self.S[root] = self.S[root << 1] + self.S[root << 1 | 1]

    def _down(self, l, r, root):
        if self.A[root]:
            mid = (l + r) >> 1
            self._lazy(l, mid, root << 1, self.A[root])
            self._lazy(mid + 1, r, root << 1 | 1, self.A[root])
            self.A[root] = 0

    def _lazy(self, l, r, root, v):
        self.S[root] += v * (r - l + 1)
        self.A[root] += v

    def add(self, L, R, V):
        self._add(1, 1, self.n, L, R, V)

    def _add(self, root, l, r, L, R, V):
        if r < L or l > R:
            return
        if L <= l <= r <= R:
            self._lazy(l, r, root, V)
            return
        self._down(l, r, root)
        mid = (l + r) >> 1
        self._add(root << 1, l, mid, L, R, V)
        self._add(root << 1 | 1, mid + 1, r, L, R, V)
        self._up(root)

    def query(self, L, R):
        return self._query(1, 1, self.n, L, R)

    def _query(self, root, l, r, L, R):
        if r < L or l > R:
            return 0
        if L <= l <= r <= R:
            return self.S[root]
        self._down(l, r, root)
        mid = (l + r) >> 1
        return self._query(root << 1, l, mid, L, R) + self._query(root << 1 | 1, mid + 1, r, L, R)

import sys

n, m = map(int, sys.stdin.readline().split())
nums = list(map(int, sys.stdin.readline().split()))
tree = SegmentTree(nums)
res = []
for _ in range(m):
    ops = list(map(int, sys.stdin.readline().split()))
    if ops[0] == 1:
        tree.add(ops[1], ops[2], ops[3])
    else:
        res.append(str(tree.query(ops[1], ops[2])))
sys.stdout.write('\n'.join(res))