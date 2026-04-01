'''
쿼터 = 0.25 q
다임 = 0.10 d
니켈 = 0.05 n
페니 = 0.01 p
'''
# t = int(input())
# c = float(input()) #센트

# for i in range(t):
#     q = i // 25
#     d = (i % 25) // 10
#     n = ((i % 25) % 10) // 5
#     p = ((i % 25) % 10) % 5
#     print("%d %d %d %d" %(q, d, n, p))

changes = [25, 10, 5, 1]
t = int(input())

for _ in range(t):
    c = int(input())
    res = []
    
    for i in changes:
        res.append(c // i)
        c = c % i

    print(*res)
