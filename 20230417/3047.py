'''
시간 제한 : 1초 / 메모리 제한 : 128 MB
3 수 입력받음
abc 순서대로 나열하기
a<b<c
'''

a, b, c = list(map(int, input().split()))
alp = input()
a, b, c = sorted((a, b, c))

for i in alp:
    if i == 'A':
        print(a, end=' ')
    elif i == 'B':
        print(b, end=' ')
    else:
        print(c, end=' ')
        

#작동되기는 하지만 메모리 초과가 뜸
nums = list(map(int, input().split()))
alp = input()
nums.sorted()

for i in alp:
    if i == 'A':
        print(nums[0], end=' ')
    elif i == 'B':
        print(nums[1], end=' ')
    else:
        print(nums[2], end=' ')
