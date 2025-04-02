'''
https://www.luogu.com.cn/problem/P4145
支持区间sqrt的线段树 单点势能vk = sqrt(vk+1)， 终止为vk = 1,下降很快的
没有懒更新，但有大 剪枝
'''

class SegmentTree:

    def __init__(self, nums):
        self.n = n = len(nums)
        self.info_sum = [0] * (n << 2)
        self.info_max = [0] * (n << 2)
        self._build(nums)

    def _up(self, root):
        self.info_sum[root] = self.info_sum[root << 1] + self.info_sum[root << 1 | 1]
        self.info_max[root] = max(self.info_sum[root << 1], self.info_sum[root << 1 | 1])

    def _build(self, nums):
        def f(l, r, root):
            if l == r:
                self.info_max[root] = self.info_sum[root] = nums[l - 1]
                return
            mid = (l + r) >> 1
            f(l, mid, root << 1)
            f(mid + 1, r, root << 1 | 1)
            self._up(root)

        f(1, self.n, 1)

    def query(self, L, R):
        def f(l, r, root):
            if r < L or l > R: return 0
            if L <= l and r <= R: return self.info_sum[root]
            mid = (l + r) >> 1
            return f(l, mid, root << 1) + f(mid + 1, r, root << 1 | 1)

        return f(1, self.n, 1)

    def sqrt(self, L, R):
        def f(l, r, root):
            # 剪枝，如果这个区间的最大值<=1了(题目保证最小值为1)，就不需要sqrt了
            if r < L or l > R or self.info_max[root] == 1: return
            # 没有懒更新操作，just do it，但有剪枝
            if l == r:
                self.info_sum[root] = self.info_max[root] = int(self.info_max[root] ** 0.5)
                return
            mid = (l + r) >> 1
            f(l, mid, root << 1)
            f(mid + 1, r, root << 1 | 1)
            self._up(root)

        f(1, self.n, 1)


import sys

n = int(sys.stdin.readline())
nums = list(map(int, sys.stdin.readline().split()))
tree = SegmentTree(nums)
res = []
_ = int(sys.stdin.readline())
for line in sys.stdin.readlines():
    op, l, r = list(map(int, line.split()))
    if op == 0:
        tree.sqrt(l, r)
    else:
        res.append(str(tree.query(l, r)))
sys.stdout.write('\n'.join(res))
