# x, y = map(str, input().split())

# x_li = list(map(int, x))
# y_li = list(map(int, y))

# x_li.reverse()
# y_li.reverse()

# sum = x_li+y_li

# print(''.join((map(str, sum.reverse))))

x, y = list(map(str, input().split()))

rv_x = int(str(x)[::-1])
rv_y = int(str(y)[::-1])

sum = rv_x + rv_y
result = int(str(sum)[::-1])

print(result)
