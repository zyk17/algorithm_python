# n = int(sys.stdin.readline().strip())
# sys.stdout.write(str(n) + '\n')
import random
from sortedcontainers import SortedDict

dic = SortedDict()
dic[1] = 0
dic[9] = 0
dic[5] = 0
del dic[3]
print(dic.bisect_left(0))
print(dic.bisect_left(1))
print(dic.bisect_left(2))
print(dic.bisect_left(3))
print(dic.bisect_left(4))
print(dic.bisect_left(5))
print(dic.bisect_left(6))