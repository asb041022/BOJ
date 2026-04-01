# nums = list(map(int, input()))
# for i in nums:
    
# for j in nums:
#     cnt = nums.count(i)

a = int(input())
b = int(input())
c = int(input())

result = list(str(a * b * c))

for i in range(10):
    print(result.count(str(i)))