'''
1-6까지
마지막자리 = 검증수 = (5자리 각각 제곱의 합)%10 나머지
'''
nums = list(map(int, input().split())) #숫자 5개를 받아
a = 0

for i in nums:
    a += i**2
print(a%10)
    