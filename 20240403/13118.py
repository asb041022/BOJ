# 첫번째줄 : 사람 위치 정수 p1~4 우측이동
# 두번째줄 : 사과의 정보 (x,y)와 r
# x좌표값 = 사람 위치 => 충돌 => index + 1 만큼의 숫자 출력

p_site = list(map(int, input().split()))
x,y,r = map(int, input().split())

for i in range(len(p_site)):
    if p_site[i] == x:
        answer = p_site.index(x)+1
        break
    else:
        answer = 0
    
print(answer)

