k = int(input())
a, b, c, d = map(int, input().split())

ak = (a*k + b)
ck = (c*k + d)

if ak == ck:
    print("Yes %d" %ak)
else:
    print("No")