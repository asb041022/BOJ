num_li = []
n_max = -1
x = 0
y = 0

for _ in range(9):
    nums = list(map(int, input().split()))
    num_li.append(nums)

for i in range(9):
    for j in range(9):
        if n_max < num_li[i][j]:
            n_max = num_li[i][j]
            x = i + 1
            y = j + 1
print(n_max)
print(x , y)