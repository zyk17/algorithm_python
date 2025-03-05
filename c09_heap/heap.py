'''
堆是完全二叉树，这里是用了数组实现：
    左节点: i * 2 + 1, 右节点: i * 2 + 2
    父节点: (i - 1) // 2 向下取整使得不管自己是左节点还是右节点都是一个公式
大顶堆，堆顶元素为最大的
在每棵子树上：根都是最大的
'''


def heap_insert(nums, i):
    '''
    插入，只往上看
    :param nums: 维护的堆
    :param i: 在i位置插入元素
    '''
    # note: in python -1//2=-1, 且-1表示访问最后一个元素
    while (parent := (i - 1) // 2) >= 0 and nums[i] > nums[parent]:
        nums[i], nums[parent] = nums[parent], nums[i]
        i = parent

def heapify(nums, i, size):
    '''
    向下调整，只往下看。找子节点中最大的替换，让他来当新子树的根，且循环下去
    :param nums: 维护的堆
    :param i: 在i位置
    :param size: 堆的大小,确保往下看的时候不越界
    '''
    while (l := i * 2 + 1) < size:
        r = l + 1
        best_child = r if (r < size and nums[r] > nums[l]) else l
        best = best_child if nums[best_child] > nums[i] else i
        if best == i:
            break
        nums[i], nums[best] = nums[best], nums[i]
        i = best