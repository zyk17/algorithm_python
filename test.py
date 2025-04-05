# n = int(sys.stdin.readline().strip())
# sys.stdout.write(str(n) + '\n')


def f():
    print("hello")
    return True

print("=======")
True and f()
print("=======")
False and f()
print("=======")

res = False or (None and f())
print(res)
print("========")
print(0 + None)
