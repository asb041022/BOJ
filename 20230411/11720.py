#처음 : N개 / 두번째 : N까지 공백 없이 프린트
n = int(input())
m = str(input())

sum = 0

for i in m:
    sum += int(i) #+= 의미 : sum = sum + int(i)

print(sum)