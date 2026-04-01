'''
k가 n보다 작거나 같고, m보다는 크거나 같을때까지 반복할거야
'''

m = int(input())
n = int(input())
nums = []
k = 1

while k**2 <= n:
    # if k**2 < m:
    #     k += 1
    if m <= k**2 <= n:
        nums.append(k**2)
    k += 1
# print(nums)
if nums == []:
    print(-1)
else:
    print(sum(nums))
    print(nums[0])