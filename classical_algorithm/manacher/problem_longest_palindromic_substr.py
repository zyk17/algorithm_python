'''
https://leetcode.cn/problems/longest-palindromic-substring/description/
'''


class Solution:
    def longestPalindrome(self, s: str) -> str:
        s = '#' + '#'.join(s) + '#'
        n = len(s)
        p = [1] * n
        i, center, r = 0, 0, 0
        while i < n:
            i_prime = 2 * center - i
            radius = min(p[i_prime], r - i) if r > i else 1
            while 0 <= i - radius and i + radius < n and s[i - radius] == s[i + radius]:
                radius += 1
            if i + radius > r:
                center, r = i, i + radius
            p[i] = radius
            i += 1
        max_radius, mid = max((radius, i) for i, radius in enumerate(p))  # 相对s
        start, end = mid - max_radius + 2, mid + max_radius - 1
        return s[start: end: 2]


# word = 'ccc'
# word = 'babad'
# word = 'cbbd'
word = 'a'
print(Solution().longestPalindrome(word))
