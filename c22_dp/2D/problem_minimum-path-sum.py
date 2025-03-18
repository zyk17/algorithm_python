'''
https://leetcode.cn/problems/minimum-path-sum/
'''
from typing import List

class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        # 最后一列
        for i in range(m-2, -1, -1):
            grid[i][-1] += grid[i+1][-1]
        # 最后一列
        for j in range(n-2, -1, -1):
            grid[-1][j] += grid[-1][j+1]
        for i in range(m-2, -1, -1):
            for j in range(n-2, -1, -1):
                grid[i][j] = min(grid[i+1][j], grid[i][j+1]) + grid[i][j]
        return grid[0][0]