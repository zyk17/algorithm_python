'''
测试
'''

class Node:
    def __init__(self, key, value, left=None, right=None, size=1):
        self.key = key
        self.value = value
        self.left = left
        self.right = right
        self.size = size
    def __repr__(self):
        return f'{{key: {self.key}, value: {self.value}, size: {self.size}}}'

class ScapegoatTree:
    def __init__(self, alpha = 0.7):
        self.root = None
        self.alpha = alpha

        # maintain: node 平衡的节点, father: node的父节点, left: node是father的左节点else 右节点
        self.maintain_node = None
        self.maintain_father = None
        self.maintain_left = True

        # collect: 收集需要调整的节点们，以中序遍历； size: 收集了多少个,复用这个数组
        self.collect = []
        self.collect_size = 0

        # 测试属性：为了测试总共调整了多少个节点
        self.total_adjust_time = 0
        self.total_adjust_nodes = 0

    def height(self):
        def f(root):
            if not root: return 0
            return 1 + max(f(root.left), f(root.right))
        return f(self.root)

    def _up(self, root):
        # root.size = 1 + (root.left.size if root.left else 0) + (root.right.size if root.right else 0)
        size = 1 + (root.left.size if root.left else 0) + (root.right.size if root.right else 0)
        root.size = size

    def _collect(self, root):
        collect = self.collect
        self.collect_size = 0
        def f(root):
            if root:
                f(root.left)
                collect[self.collect_size] = root
                self.collect_size += 1
                f(root.right)
        if len(collect) < root.size:
            collect += [None] * (root.size - len(collect))
        f(root)

    def _build(self):
        collect = self.collect
        def f(l, r):
            if l > r: return None
            m = l + r >> 1
            collect[m].left = f(l, m-1)
            collect[m].right = f(m+1, r)
            self._up(collect[m])
            return collect[m]
        return f(0, self.collect_size - 1)

    def _rebuild(self):
        maintain_node, maintain_father, maintain_left = self.maintain_node, self.maintain_father, self.maintain_left
        if maintain_node:           # 是否又不平衡
            self._collect(maintain_node)
            if self.collect_size:       # 是否真的不平衡
                # 测试属性
                self.total_adjust_time += 1
                self.total_adjust_nodes += self.collect_size
                if not maintain_father:     # 是否是根节点
                    self.root = self._build()
                elif maintain_left:
                    maintain_father.left = self._build()
                else:
                    maintain_father.right = self._build()

    def _isbalance(self, root):
        return self.alpha * root.size >= max(root.left.size if root.left else 0, root.right.size if root.right else 0)
    def _connect_node(self, father, node, left):
        if not father:
            self.root = node
        elif left:
            father.left = node
        else:
            father.right = node

    def _get(self, root, k):
        if root is None:
            return None
        elif k < root.key:
            return self._get(root.left, k)
        elif k > root.key:
            return self._get(root.right, k)
        return root

    def _add(self, k, v):
        def f(father, root, left):
            if not root:
                self._connect_node(father, Node(k, v), left)
            else:
                if k < root.key:
                    f(root, root.left, True)
                elif k > root.key:
                    f(root, root.right, False)
                else:
                    root.value = v
                self._up(root)
                # if not self._isbalance(root):     # 维护最高层的平衡，还是只是第一个不平衡的，(严格平衡，还是局部性平衡)
                if not self.maintain_node and not self._isbalance(root):
                    self.maintain_node, self.maintain_father, self.maintain_left = root, father, left

        self.maintain_node, self.maintain_father, self.maintain_left = None, None, None
        f(None, self.root, None)
        self._rebuild()
    def _delete(self, k):
        def f(father, root, left):
            if not root: return
            if k < root.key:
                f(root, root.left, True)
            elif k > root.key:
                f(root, root.right, False)
            else:
                if not root.left:
                    root = root.right
                elif not root.right:
                    root = root.left
                else:
                    most_left = root.right  # 右树的最左节点
                    while most_left.left:
                        most_left = most_left.left
                    root.right = self._delete_most_left(root.right, most_left)
                    most_left.left = root.left
                    most_left.right = root.right
                    root = most_left
                self._connect_node(father, root, left)
            if root:
                self._up(root)
                # if not self._isbalance(root):
                if not self.maintain_node and not self._isbalance(root):
                    self.maintain_node, self.maintain_father, self.maintain_left = root, father, left

        self.maintain_node, self.maintain_father, self.maintain_left = None, None, None
        f(None, self.root, None)
        self._rebuild()

    def _delete_most_left(self, node, most_left):
        if node == most_left: return most_left.right
        node.left = self._delete_most_left(node.left, most_left)
        self._up(node)
        return node


    # ******************** 基本api ****************************
    def put(self, key, value):
        self._add(key, value)

    def get(self, key):
        target = self._get(self.root, key)
        if not target: raise KeyError(key)
        return target.value

    def remove(self, key):
        self._delete(key)

    def size(self):
        return self.root.size if self.root else 0

    __getitem__ = get
    __setitem__ = put
    __delitem__ = remove
    __len__ = size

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

def test_func():
    tree = ScapegoatTree()
    tree[1] = '1.0'
    tree[3] = '3.1'
    tree[5] = 'e'
    print(tree[1], tree[3], tree[5])
    tree[3] = '3.134'
    tree[5] = 'e^2'
    tree[6] = 'e^3'
    del tree[1]
    print(tree[3], tree[5], tree[6])
    print(len(tree))
    print(tree.floor(0), tree.floor(1), tree.floor(2), tree.floor(3), tree.floor(4), tree.floor(5), tree.floor(6))
    print(tree.ceil(0), tree.ceil(1), tree.ceil(2), tree.ceil(3), tree.ceil(4), tree.ceil(5), tree.ceil(6))
def test_func2(n = 1000000, alpha = 0.7):
    tree = ScapegoatTree(alpha)
    for i in range(1, n + 1):
        tree.put(i, i)
    print(f'树的平衡因子: {tree.alpha}, 当元素共有{n}个，最坏情况: 树的高度: {tree.height()}, 总共调整{tree.total_adjust_time}次，共调整了{tree.total_adjust_nodes}个节点')

def test_performance(n_operation=1000, n_test_time=100, min_key=-1000, max_key=1000):
    import sortedcontainers, random, time
    ops = lambda x: '新增' if x < 45 else '查询' if x < 90 else '删除'
    for _ in range(n_test_time):
        tree = ScapegoatTree()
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
                print(f'op:{ops(op)},当前树的大小: [{len(tree), len(right)}] 替罪羊树耗时:{s2-s1}, sorted_map: {s3-s2}')
        print('done')

if __name__ == '__main__':
    print("功能测试1: 测试基本功能")
    test_func()
    print("基本功能测试1结束")
    print("功能测试2: 测试测试平衡调整")
    while True:
        print("\t请输入总共节点数量，和平衡因子(0.5, 1), (输入s停止)：")
        s = input()
        if s == 's': break
        split = s.split()
        n, alpha = int(split[0]), float(split[1])
        test_func2(n, alpha)

    print("性能测试: 输入任意键开始")
    input()
    n_operation = 1000000
    n_test_time = 100
    min_key = -1000000
    max_key = 1000000
    test_performance(n_operation, n_test_time, min_key, max_key)
