'''
n개의 사탕 묶음에는 ai개의 사탕이 이:ㅆ음
짝수로만 가져가야함
최대로 가져갈 수 있는 사탕 수
입력:
첫줄 : 사탕묶음 개수 n
둘째줄 : 각 묶음에 담긴 사탕 개수
출력:
가져갈 수 있는 사탕 수 출력
홀수개만 가능하면 0개
int(input)으로 n을 받고
리스트로 묶음당 사탕 수를 받은 후 오름차순 정렬
=> n만큼 돌릴거야
리스트의 전체합-첫 인덱스부터 빼가며 짝수면 그만 / 홀수면 다음 인덱스 빼기

'''
'''
n = int(input())
num = list(map(int, input().split()))
result = sorted(num) #정렬된 캔디 수
n_sum = sum(result) #캔디 전체의 합

for i in range(len(result)):
    if (n_sum - result[i]) % 2 == 0:     
        print(n_sum-result[i])
        break
    else:
        print(0)
'''

import sys

n = int(sys.stdin.readline())
nums = list(map(int, sys.stdin.readline().split()))

sum_of_nums = sum(nums)

if sum_of_nums % 2 != 0:
    nums = sorted(nums)
    for num in nums:
        if num % 2 != 0:
            sum_of_nums -= num
            break

print(sum_of_nums)
