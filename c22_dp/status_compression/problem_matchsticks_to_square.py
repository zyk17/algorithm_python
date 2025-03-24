'''
https://leetcode.cn/problems/matchsticks-to-square/description/
'''
from functools import cache
from typing import List


class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        n = len(matchsticks)
        total = sum(matchsticks)
        if total % 4 != 0: return False
        side_len = total // 4

        final_status = (1 << n) - 1
        # status: status[i] == 0 表示可以使用，1表示用过了
        # cur_len: 目前做的边长的长度
        # rest: 还剩多少过变成没有做完
        @cache
        def f(status, cur_len):
            if cur_len > side_len: return False
            if cur_len == side_len:
                cur_len = 0
                if status == final_status:
                    return True
            for i in range(n):
                if status >> i & 1: continue
                if f(status | (1 << i), cur_len + matchsticks[i]):
                    return True
            return False

        return f(0, 0)
