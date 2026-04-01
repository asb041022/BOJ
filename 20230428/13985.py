#https://www.acmicpc.net/problem/13985

li = input().split()
a = int(li[0])
b = int(li[2])
c = int(li[4])
if a + b == c:
    print("YES")
else:
    print("NO")

'''
a, b, c = map(int, input().split())
if a + b == c:
    print("YES")
else:
    print("NO")
'''