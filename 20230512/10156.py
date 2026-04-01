k, n, m = map(int, input().split()) #k = 과자 가격 / n = 과자 수 / m = 가진돈
money = (k*n)-m

if money > 0:
    print(money)
else:
    print(0)