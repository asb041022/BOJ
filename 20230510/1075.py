# n = int(input()) #나눠지는 수
# f = int(input()) #나누는 수
# plus = []
# minus = []
   
# k = f - (n%f) # 나누는 수 - 나머지

# for i in range(n+k):
#     plus.append(i)
# for j in range(n-k):
#     minus.append(str(j))

# print(plus, minus)

# print(min(plus[-2:], minus[-2:]))

n = input()
f = int(input())

temp = int(n[:-2] + '00')

while True:
    if temp % f == 0:
        break
    temp += 1
    
print(str(temp)[-2:])
