#w 2 m 1 필수 / 최대 팀 개수 구하기 / 참여해야하는 인턴십 인원 
w, m, k = map(int, input().split())
cnt = 0

while w + m >= k and w >= 0 and m >= 0:
    w -= 2
    m -= 1
    cnt += 1
print(cnt - 1)