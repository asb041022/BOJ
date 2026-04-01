'''
A%B = 나머지
입력받은 10개의 수%42 했을때 서로 다른 값이 몇개 있는지 출력
중복 제거를 써야하지 않을까?
'''
import xdrlib


nums = list(int(input()))
result = []

for i in nums:
    result = i % 42
a = list(set(result))
print(a.count(xdrlib))

'''
num = []
for i in range (0, 10):
    a = int(input())
    a = a % 42
    num.append(a)
result = len(set(num))
print(result)
'''