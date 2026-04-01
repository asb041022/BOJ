'''
상덕버거
중덕버거
하덕버거
콜라
사이다

가격합 - 50 = 세트가격
'''
burger = []
drink = []

for _ in range(3):
    burger.append(int(input()))
for _ in range(2):
    drink.append(int(input()))

set = min(burger) + min(drink) - 50
print(set)