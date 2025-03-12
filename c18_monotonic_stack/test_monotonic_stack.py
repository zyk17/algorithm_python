'''
https://www.nowcoder.com/practice/2a2c00e7a88a498693568cef63a4b7bb
'''
import sys
from collections import deque

def f(nums):
    n = len(nums)
    ans = [[-1, -1] for _ in range(n)]
    # 入栈，与收集答案
    stack = deque([])
    for i, num in enumerate(nums):
        if not stack or num > nums[stack[-1]]:
            # 如果栈中没有元素，或者我比栈中元素大，进栈
            stack.append(i)
        else:
            while stack and nums[stack[-1]] >= num:
                target = stack.pop()
                ans[target][0] = stack[-1] if stack else -1
                ans[target][1] = i  # 如果没有重复值没有问题。但是有重复值即arr[target] == arr[i],
                # 那么后续还需要调整这个答案，为后续正确的。
                # 例如这有一个重复值，那他右边的答案可能是i位置的右边的答案，或者是i位置还不对是更右边
                # 所以后续还需从右向左修复答案
            stack.append(i)
    # 将剩余在栈中的元素收集答案
    while stack:
        target = stack.pop()
        ans[target][0] = stack[-1] if stack else -1
        ans[target][1] = -1  # 没有右边比自己小的

    # 修复重复值之间的答案
    for i in range(n - 1, -1, -1):
        target = ans[i][1]
        if target != -1 and nums[i] == nums[target]:
            # 如果，我是重复值，且我是被重复值干出栈的，那我的答案，就依赖于右边这位
            ans[i][1] = ans[target][1]
    return ans


# n = int(input())
# nums = list(map(int, input().split()))
n = int(sys.stdin.readline())
nums = list(map(int, sys.stdin.readline().split()))
ans = f(nums)
for l, r in ans:
    # print(l, r)
    sys.stdout.write(str(l) + " " + str(r) + '\n')