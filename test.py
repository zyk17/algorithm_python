## 读取输入
# n = int(sys.stdin.readline().strip())
## 输出结果
# sys.stdout.write(str(n) + '\n')

# arr = ['1', '2', '-3', '4', '0', '6', '7', '8', '9']
# # print(list(map(int, arr)))
# # for t in map(int, arr):
# #     print(t)
# transfer = lambda x: 1 if x > 0 else -1 if x < 0 else 0
# arr = list(map(transfer, map(int, arr)))
# print(arr)


l, r = [i for i in range(1, 10)], [-i for i in range(1, 10)]
print(l, r)
print(list(zip(l, r)))

print(1e9+7)
print(10 ** 9 + 7)