# n = int(sys.stdin.readline().strip())
# sys.stdout.write(str(n) + '\n')
import random


print(True, ~True, not True)
print(False, ~False, not False)

for _ in range(100):
    num = random.randint(0, 10000000000)
    print(-num, (~num) + 1)