import random


def insertion_sort(arr):
    n = len(arr)
    for i in range(1, n):
        for j in range(i, 0, -1):
            if arr[j] < arr[j - 1]:
                arr[j], arr[j - 1] = arr[j - 1], arr[j]


arr = [random.randint(-100, 100) for _ in range(10)]
print(arr)
insertion_sort(arr)
print(arr)
