'''
7개의 자연수를 바음
홀수를 모두 고름
그 합을 구하고
최솟값을 출력
홀수가 없으면? -1 출력
'''
nums_li = []

for i in range(7):
    nums = int(input())
    if nums%2 != 0:
        nums_li.append(nums)
if not nums_li:
    print(-1)
else:   
    n_sum = sum(nums_li)
    print(n_sum)
    snums = sorted(nums_li)
    print(snums[0])