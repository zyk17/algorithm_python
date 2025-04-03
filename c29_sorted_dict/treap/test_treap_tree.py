'''
测试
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

    def _left_rotate(self, node):  # 左旋,左边节点为新头，同时保证仍为搜索树
        right = node.right  # 不判空，因为只有不平衡才调用，所以默认右肯定有
        node.right = right.left
        right.left = node
        return right

    def _right_rotate(self, node):  # 与左旋对称相似
        left = node.left
        node.left = left.right
        left.right = node
        return left

    def _maintain(self, node):
        if not node: return None
        if node.left and node.left.priority > node.priority:
            node = self._right_rotate(node)
        if node.right and node.right.priority > node.priority:
            node = self._left_rotate(node)
        return node


    def _get(self, node, k):
        if node is None:
            return None
        elif k < node.key:
            return self._get(node.left, k)
        elif k > node.key:
            return self._get(node.right, k)
        return node

    def _add(self, node, k, v):
        if node is None:
            self.size += 1
            return Node(k, v)
        elif k < node.key:
            node.left = self._add(node.left, k, v)
        elif k > node.key:
            node.right = self._add(node.right, k, v)
        else:
            node.value = v
        return self._maintain(node)

    def _delete(self, node, k):
        if k < node.key:
            node.left = self._delete(node.left, k)
        elif k > node.key:
            node.right = self._delete(node.right, k)
        else:
            # 没左没右直接删，只有一个孩子节点，孩子节点替换我
            if not node.left:
                node = node.right
            elif not node.right:
                node = node.left
            else:
                # 既有左又有右利用堆的特性，来维护
                if node.left.priority >= node.right.priority:
                    node = self._right_rotate(node)
                    node.right = self._delete(node.right, k)
                else:
                    node = self._left_rotate(node)
                    node.left = self._delete(node.left, k)
        return self._maintain(node)

    # ******************** 基本api ****************************
    def put(self, key, value):
        self.root = self._add(self.root, key, value)

    def get(self, key):
        target = self._get(self.root, key)
        if not target: raise KeyError(key)
        return target.value

    def remove(self, key):
        if self._get(self.root, key):
            self.size -= 1
            self.root = self._delete(self.root, key)
            pass

    def get_size(self):
        return self.size

    __getitem__ = get
    __setitem__ = put
    __delitem__ = remove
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

    def is_bst(self):
        def f(root):
            if not root: return True, float('inf'), float('-inf')
            linfo = f(root.left)
            rinfo = f(root.right)
            is_bst = linfo[0] and rinfo[0] and linfo[2] < root.key < rinfo[1]
            minv = min(linfo[1], root.key, rinfo[1])
            maxv = max(linfo[2], root.key, rinfo[2])
            return is_bst, minv, maxv
        return f(self.root)[0]


def test_func():
    tree = TreapTree()
    tree[3] = '3.1'
    tree[1] = '1.0'
    tree[5] = 'e'
    tree[6] = 'e'
    print(tree[1], tree[3], tree[5])
    print(tree.is_bst())
    del tree[1]
    print(tree.floor(0), tree.floor(1), tree.floor(2), tree.floor(3), tree.floor(4), tree.floor(5), tree.floor(6))
    print(tree.ceil(0), tree.ceil(1), tree.ceil(2), tree.ceil(3), tree.ceil(4), tree.ceil(5), tree.ceil(6))

def test(n_operation=1000, n_test_time=100, min_key=-1000, max_key=1000):
    import sortedcontainers, random, time
    ops = lambda x: '新增' if x < 45 else '查询' if x < 90 else '删除'
    for _ in range(n_test_time):
        tree = TreapTree()
        right = sortedcontainers.SortedDict()
        for _ in range(n_operation):
            k, v = random.randint(min_key, max_key), random.randint(min_key, max_key)
            op = random.randint(0, 99)
            # 45概率,新增，查询，10概率删除
            if op < 45:
                s1 = time.time() * 1000
                tree[k] = v
                s2 = time.time() * 1000
                right[k] = v
                s3 = time.time() * 1000
            elif op < 90:
                try:
                    s1 = time.time() * 1000
                    r1 = tree[k]
                    s2 = time.time() * 1000
                    r2 = right[k]
                    s3 = time.time() * 1000
                    assert r1 == r2, 'oops'
                except(KeyError):
                    s1 = s2 = s3 = 0
            else:
                try:
                    s1 = time.time() * 1000
                    del tree[k]
                    s2 = time.time() * 1000
                    del right[k]
                    s3 = time.time() * 1000
                except(KeyError):
                    s1 = s2 = s3 = 0
            if s1:
                print(f'op:{ops(op)},当前树的大小: [{len(tree), len(right)}] Treap耗时:{s2-s1}, sorted_map: {s3-s2}')
                pass
        print('done')

if __name__ == '__main__':
    test_func()
    n_operation = 1000000
    n_test_time = 100
    min_key = -1000000
    max_key = 1000000
    test(n_operation, n_test_time, min_key, max_key)
