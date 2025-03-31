'''
https://www.luogu.com.cn/problem/P3372
'''

MAXN = 200001
S = [0] * (MAXN)
A = [0] * (MAXN)

n = 0

def _build(nums):
    def f(l, r, root):
        if l == r:
            S[root] = nums[l-1]
        else:
            mid = (l + r) >> 1
            f(l, mid, root << 1)
            f(mid + 1, r, root << 1 | 1)
            _up(root)
        A[root] = 0

    f(1, len(nums), 1)  # 区间[1, n], root节点1

def _up(root):
    S[root] = S[root << 1] + S[root << 1 | 1]

def _down(l, r, root):
    if A[root]:
        mid = (l + r) >> 1
        _lazy(l, mid, root << 1, A[root])
        _lazy(mid + 1, r, root << 1 | 1, A[root])
        A[root] = 0

def _lazy(l, r, root, v):
    S[root] += v * (r - l + 1)
    A[root] += v

def add(L, R, V):
    def f(l, r, root):
        if r < L or l > R: return       # 没这个区间的事情
        if L <= l <= r <= R:            # 如果任务区间，包含了当前区间。直接蓝更新
            _lazy(l, r, root, V)
            return
        # 包含了一部分当前区间，那只能下发了。懒更新内容要下发
        _down(l, r, root)
        mid = (l + r) >> 1
        f(l, mid, root << 1)
        f(mid + 1, r, root << 1 | 1)
        # 子节点更新完毕了，要更新当前节点的值
        _up(root)

    f(1, n, 1)

def query(L, R):
    def f(l, r, root):
        # same case like add
        if r < L or l > R: return 0
        if L <= l <= r <= R:
            return S[root]
        # 包含了一部分当前区间，还要往下分别收集，且要考虑懒更新内容
        _down(l, r, root)
        mid = (l + r) >> 1
        return f(l, mid, root << 1) + f(mid + 1, r, root << 1 | 1)
    return f(1, n, 1)

# nums = [2,123,12,412,4,12,2,512,512,5,12,5,21,1]
# n = len(nums)
# _build(nums)
# print(query(2, 5))
# add(2, 3, 2)
# print(query(3, 4))
# add(1, 5, 1)
# print(query(1, 10))

import sys

n, m = map(int, sys.stdin.readline().split())
nums = list(map(int, sys.stdin.readline().split()))
tree = _build(nums)
res = []
for _ in range(m):
    ops = list(map(int, sys.stdin.readline().split()))
    if ops[0] == 1:
        add(ops[1], ops[2], ops[3])
    else:
        res.append(str(query(ops[1], ops[2])))
sys.stdout.write('\n'.join(res))