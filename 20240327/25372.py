n = int(input())

for _ in range(n):
    n = input().rstrip()
    if (6 <= len(n) <= 9):
        print("yes")
    else:
        print("no")
