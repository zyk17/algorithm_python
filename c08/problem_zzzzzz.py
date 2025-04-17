from collections import Counter
from typing import List


class Solution:
    def maxDistance(self, arrays: List[List[int]]) -> int:
        minimum = float('inf')
        maximum = float('-inf')
        ans = -1
        for array in arrays:
            ans = max(ans, maximum - array[0], array[-1] - minimum)
            maximum = max(maximum, array[-1])
            minimum = min(minimum, array[0])
        return ans

    def wiggleSort(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        nums.sort()
        for i in range(1, len(nums) - 1, 2):
            nums[i], nums[i + 1] = nums[i + 1], nums[i]
    def reverseWords(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        def reverse(i, j):
            while i < j:
                s[i], s[j] = s[j], s[i]
                i, j = i + 1, j - 1

        i, j = 0, 0
        n = len(s)
        while i < n:
            j = i
            while j < n and s[j] != ' ':
                j += 1
            reverse(i, j - 1)
            i = j + 1
        reverse(0, n - 1)


    def shortestWay(self, source: str, target: str) -> int:
        counter = Counter(source)
        counter2 = Counter(target)
        res = 0
        for c, cnt in counter2.items():
            if c not in counter:
                return -1


source = "abc"
target = "abcbc"
print(Solution().shortestWay(source, target))