## 读取输入
# n = int(sys.stdin.readline().strip())
## 输出结果
# sys.stdout.write(str(n) + '\n')
import collections



a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(f"a 的标识符: {id(a)}")
print(f"b 的标识符: {id(b)}")
print(f"c 的标识符: {id(c)}")

# 判断 a 和 b 是否引用同一个对象
print(f"a 和 b 是否引用同一个对象: {id(a) == id(b)}")
# 判断 a 和 c 是否引用同一个对象
print(f"a 和 c 是否引用同一个对象: {id(a) == id(c)}")