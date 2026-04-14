import sys

n = int(sys.stdin.readline())

for i in range (1, 10, 1):
    result = n*i
    print(f"{n} * {i} = {result}")