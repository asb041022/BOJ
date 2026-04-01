n, x = map(int, input().split())
nums = list(map(int, input().split()))

result = [] #리스트 불러요

for i in nums:
    if i < x:
        result.append(i) #리스트 추가 => append
print(*result) # * = 테두리 사라짐 ㅅㄱ
