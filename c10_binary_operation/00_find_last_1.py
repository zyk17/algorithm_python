

# 找到 某个数 2进制中 最后一个1 的位置
x = 0b0101000
last_1 = x & (-x)
print(bin(x), bin(-x))
print(bin(last_1))