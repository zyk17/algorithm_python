'''
https://leetcode.cn/problems/cheapest-flights-within-k-stops/
'''

from typing import List

import numpy as np

class Solution:
    # 阉割版 bellman-ford
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        cur = np.full(n, np.inf)
        cur[src] = 0
        for _ in range(k + 1):
            # next = cur[:]
            next = cur.copy()   # 坑
            for u, v, w in flights:
                if cur[u] != np.inf:
                    next[v] = min(next[v], cur[u] + w)
            # print(next, cur)
            cur = next
        return -1 if cur[dst] == np.inf else int(cur[dst])
    def findCheapestPrice2(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        cur = [float('inf')] * n
        cur[src] = 0
        for _ in range(k + 1):
            next = cur[:]
            for u, v, w in flights:
                if cur[u] != float('inf'):
                    next[v] = min(next[v], cur[u] + w)
            # print(next, cur)
            cur = next
        return -1 if cur[dst] == float('inf') else cur[dst]

