'''
测试
'''

import random

class Node:
    def __init__(self, key, value, level):
        self.key = key
        self.value = value
        self.next = [None] * (level + 1)  # next[i] 表示在i层当前节点的next指针
    def __repr__(self):
        return f'{{key: {self.key}, value: {self.value}}}'


class SkipList:
    def __init__(self, p = 0.5):
        self.P = p
        self.head = Node(None, None, 0)
        self.max_level = 0
        self.size = 0

    def _random_level(self):
        level = 0
        while random.random() < self.P:
            level += 1
        while self.max_level < level:
            self.head.next.append(None)
            self.max_level += 1
        return level

    def _most_right_in_level(self, cur, level, key):
        # 在level层 < key 的最右位置
        while cur.next[level] and cur.next[level].key < key:
            cur = cur.next[level]
        return cur

    def _most_right_in_Tree(self, key):
        # 在第0层(所有元素) < key 的最右位置
        cur = self.head
        for level in range(self.max_level, -1, -1):
            cur = self._most_right_in_level(cur, level, key)
        return cur

    def _get(self, key):
        less = self._most_right_in_Tree(key)
        find = less.next[0]
        return find if find and find.key == key else None

    def _add(self, key, value):
        find = self._get(key)
        if find:
            find.value = value
        else:
            level = self._random_level()
            node = Node(key, value, level)
            cur = self.head
            for lvl in range(self.max_level, level -1, -1):
                cur = self._most_right_in_level(cur, lvl, key)
            for lvl in range(level, -1, -1):
                cur = self._most_right_in_level(cur, lvl, key)
                node.next[lvl] = cur.next[lvl]
                cur.next[lvl] = node
            self.size += 1

    def _delete(self, key):
        find = self._get(key)
        if not find: return
        self.size -= 1
        cur = self.head
        for level in range(self.max_level, -1, -1):
            cur = self._most_right_in_level(cur, level, key)
            if cur.next[level] == find:
                cur.next[level] = find.next[level]

    # ******************** 测试api ****************************
    def print(self):
        print()
        print("*" * 100)
        for level in reversed(range(self.max_level + 1)):
            print(f'level: {level}')
            cur = self.head
            res = []
            while cur.next[level]:
                cur = cur.next[level]
                res.append(str(cur.key))
            print(f'[{", ".join(res)}]')
        print("*" * 100)
        print()

    # ******************** 基本api ****************************
    def put(self, key, value):
        self._add(key, value)

    def get(self, key):
        target = self._get(key)
        if not target: raise KeyError(key)
        return target.value

    def remove(self, key):
        self._delete(key)

    def size(self):
        return self.size

    __getitem__ = get
    __setitem__ = put
    __delitem__ = remove
    __len__ = size

    def floor(self, key):
        less = self._most_right_in_Tree(key)
        next = less.next[0]
        return next.key if next and next.key == key else less.key

    def ceil(self, key):
        less = self._most_right_in_Tree(key)
        next = less.next[0]
        return next.key if next else None



def test_func():
    obj = SkipList()
    obj[1] = '1.0'
    obj[3] = '3.1'
    obj[5] = 'e'
    print(obj[1], obj[3], obj[5])
    print(obj.floor(0), obj.floor(1), obj.floor(2), obj.floor(3), obj.floor(4), obj.floor(5), obj.floor(6))
    print(obj.ceil(0), obj.ceil(1), obj.ceil(2), obj.ceil(3), obj.ceil(4), obj.ceil(5), obj.ceil(6))

def test(n_operation=1000, n_test_time=100, min_key=-1000, max_key=1000):
    import sortedcontainers, random, time
    ops = lambda x: '新增' if x < 45 else '查询' if x < 90 else '删除'
    for _ in range(n_test_time):
        obj = SkipList(p=0.3)
        right = sortedcontainers.SortedDict()
        level = 0
        for _ in range(n_operation):
            k, v = random.randint(min_key, max_key), random.randint(min_key, max_key)
            op = random.randint(0, 99)
            # 45概率,新增，查询，10概率删除
            if op < 45:
                s1 = time.time() * 1000
                obj[k] = v
                s2 = time.time() * 1000
                right[k] = v
                s3 = time.time() * 1000
            elif op < 90:
                try:
                    s1 = time.time() * 1000
                    r1 = obj[k]
                    s2 = time.time() * 1000
                    r2 = right[k]
                    s3 = time.time() * 1000
                    assert r1 == r2, 'oops'
                except(KeyError):
                    s1 = s2 = s3 = 0
            else:
                try:
                    s1 = time.time() * 1000
                    del obj[k]
                    s2 = time.time() * 1000
                    del right[k]
                    s3 = time.time() * 1000
                except(KeyError):
                    s1 = s2 = s3 = 0
            if s1:
                print(f'op:{ops(op)},当前树的大小: [{len(obj), len(right)}] 跳表耗时:{s2-s1}, sorted_map: {s3-s2}')
                pass
            if level != obj.max_level:
                obj.print()
                level = obj.max_level


        print('done')

if __name__ == '__main__':
    test_func()
    n_operation = 1000000
    n_test_time = 100
    min_key = -1000000
    max_key = 1000000
    test(n_operation, n_test_time, min_key, max_key)
