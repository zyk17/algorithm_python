'''
FHQ Treap 动态空间实现
'''
import random


class Node:
    def __init__(self, key, value, left=None, right=None):
        self.key = key
        self.value = value
        self.left = left
        self.right = right
        self.priority = random.random()
    def __repr__(self):
        return f'key: {self.key}, value: {self.value}, priority: {self.priority:.5f}'


class TreapTree:
    def __init__(self):
        self.root = None
        self.size = 0
        self.sentinel_smaller = Node(None, None)
        self.sentinel_larger = Node(None, None)

    def split(self, root, key):
        def f(smaller, larger, cur):
            if not cur:
                smaller.right = larger.left = None
            else:
                if cur.key <= key:
                    smaller.right = cur
                    f(smaller.right, larger, cur.right)    # 我都小了，只用去右侧看
                else:
                    larger.left = cur
                    f(smaller, larger.left, cur.left)       # 我都大了，只用去左侧看
        f(self.sentinel_smaller, self.sentinel_larger, root)
        return self.sentinel_smaller.right, self.sentinel_larger.left

    def merge(self, small_root, large_root):
        if not small_root: return large_root
        elif not large_root: return small_root
        else:
            if small_root.priority >= large_root.priority:
                small_root.right = self.merge(small_root.right, large_root)
                return small_root
            else:
                large_root.left = self.merge(small_root, large_root.left)
                return large_root

    def _get(self, node, k):
        if node is None:
            return None
        elif k < node.key:
            return self._get(node.left, k)
        elif k > node.key:
            return self._get(node.right, k)
        return node

    def _add(self, k, v):
        find = self._get(self.root, k)
        if find:
            find.value = v
        else:
            self.size += 1
            small_tree, large_tree = self.split(self.root, k)
            small_tree = self.merge(small_tree, Node(k, v))
            self.root = self.merge(small_tree, large_tree)

    def _delete(self, k):
        find = self._get(self.root, k)
        if not find:
            return
        self.size -= 1
        small_eq_tree, large_tree = self.split(self.root, k)
        small_tree, _ = self.split(small_eq_tree, k - 1)
        self.root = self.merge(small_tree, large_tree)

    # ******************** 基本api ****************************
    def get(self, key):
        target = self._get(self.root, key)
        if not target: raise KeyError(key)
        return target.value

    def get_size(self):
        return self.size

    __getitem__ = get
    __setitem__ = _add
    __delitem__ = _delete
    __len__ = get_size

    def floor(self, key):
        def f(root):
            if root is None: return float('-inf')
            if key < root.key:
                return f(root.left)
            elif key > root.key:
                return max(root.key, f(root.right))
            else:
                return root.key

        return f(self.root)

    def ceil(self, key):
        def f(root):
            if root is None: return float('inf')
            if key < root.key:
                return min(root.key, f(root.left))
            elif key > root.key:
                return f(root.right)
            else:
                return root.key

        return f(self.root)