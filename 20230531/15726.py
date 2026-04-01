import math

a, b, c = map(int,input().split())

sol1 = a*b/c
sol2 = a/b*c

if sol1 > sol2:
    print(math.floor(sol1))
else:
    print(math.floor(sol2))