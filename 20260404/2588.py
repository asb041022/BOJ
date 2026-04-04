#2588.py

#1. 하나는 int, 하나는 list로 받은 후 list 후반 index부터 하나씩 곱한 후 결과값을 더하는 과정
a = int(input())
b = list(map(int,input()))

result = []

for i in range(len(b), 0, -1):
    result.append(a*b[i-1])

print(result[0],result[1],result[2], sep='\n')
print(result[0]+(result[1]*10)+result[2]*100)



