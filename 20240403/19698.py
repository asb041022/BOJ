n, w, h, l = map(int, input().split())

num = (w//l)*(h//l)

if num < n:
    print(num)
else:
    print(n)
