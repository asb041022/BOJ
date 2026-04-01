n = int(input())
nums = []
for _ in range(n):
    nums.append(int(input()))
result = sorted(nums)
for i in range(len(result)):
    print(result[i])