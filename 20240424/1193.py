num = int(input())
line = 1 #첫번째줄 = 1

while num > line: #num이 line보다 클동안 돌아갈거에요
    num -= line #x가 5면? 5-1 = 4 x가 4가되었으므로 4-2는 2
    line += 1 #2번째줄
    
# 짝수일경우
if line % 2 == 0:
    a = num
    b = line - num + 1
# 홀수일경우
elif line % 2 == 1:
    a = line - num + 1
    b = num

print(f'{a}/{b}')




