nums = []

for _ in range(9):
    n = int(input())
    nums.append(n)
result = max(nums)
print(result)
print(nums.index(result) + 1)