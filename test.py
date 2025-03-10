## 读取输入
# n = int(sys.stdin.readline().strip())
## 输出结果
# sys.stdout.write(str(n) + '\n')

class A:
    t = 0

    def add1(self):
        self.t += 1

    def add2(self):
        A.t += 1


a = A()
A.t += 1
print(A.t, a.t)
a.t += 1
print(A.t, a.t)
A.add1(a)
print(A.t, a.t)
A.add2(a)
print(A.t, a.t)
a.add1()
print(A.t, a.t)
a.add2()
print(A.t, a.t)
