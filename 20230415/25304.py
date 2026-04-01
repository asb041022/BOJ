'''
첫줄 : 영수증에 적힌 총 금액 x
둘쨰줄 : 영수증에 적힌 구매한 물건의 종류수 n
셋째줄 : 물건 가격 a (공백) 개수 b
금액 일치 => yes 금액 불일치 => no / if문
'''
x = int(input()) #총금액
n = int(input()) #물건 종류
sum = 0

for i in range(n):
    a, b = map(int, input().split()) #가격, 개수
    sum += a*b
if sum == x:
    print("Yes")
else:
    print("No")