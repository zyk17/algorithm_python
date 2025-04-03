# n = int(sys.stdin.readline().strip())
# sys.stdout.write(str(n) + '\n')



try:
    a = 1 / 0
except KeyError:
    print("捕获到了除零异常或值错误异常！")
