n = int(input())
d = 0
p = 0

while True:
    for _ in range(n):
        score = str(input())
        if score == "D":
            d += 1
        if score == "P":
            p += 1
    if d - p == 2 or p - d == 2:
        break
    print("%d:%d" %(d, p))