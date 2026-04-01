'''
여러개의 테스트 케이스
m = 남자 친구
f = 여자 친구
입력 마지막줄 => 00 (if m,f == 0: break)
'''

while True:
    m, f = map(int, input().split())
    if m+f == 0:
        break
    else:
        print(m+f)