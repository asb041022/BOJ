a, b, c, d, e, f = map(int, input().split())

x = (f*b - c*e)/(b*d-a*e)
y = (c*d - a*f)/(b*d-a*e)

print("%d %d" %(x,y))

'''
a, b, c, d, e, f = map(int, input().split())

for x in range(-999, 1000):
    for y in range(-999, 1000):
        if (a*i) + (b*j) == c and (d*i) + (e*j) == f:
            print(x, y)
'''