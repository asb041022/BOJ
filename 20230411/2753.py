# 4배수 / 100의 배수가 아닐때 or 400의 배수일때
#윤년 => 1 그 외 => 0
year = int(input())
if year%4 == 0 and year%100 != 0 or year%400 == 0:
    print(1)
else:
    print(0)
    
'''
배수를 한다=>곱하면 된다!!
%기호 사용
-이고 = and 혹은/또는 = or
'''