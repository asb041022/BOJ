'''
https://www.acmicpc.net/problem/2930
'''
'''
n명의 친구와 동시에 가위바위보
총 r라운드
이기면 2점 비기면 1점 지면 0점
친구들이 뭘 낼지 알고있다는 가정하에 얻을 수 있는 최고 점수를 구하는 프로그램
입력:
첫줄 = 라운드 수 r
둘째줄 = 상근이가 낸 모양 변수명 : s/가위 p/보 r/바위
셋째줄 = 친구 수 n
n개의 줄 = 친구들이 낸 모양 한줄에 한명씩
출력:
상근이가 낸 가위바위보의 점수
최대 득점으로 가위바위보를 했을때의 점수
'''
r = int(input()) #라운드 수
s_rsp = list(str(input())) #상근이 가위바위보
n = int(input()) #친구 수

for i in range(n):
    f_rsp = list(str(input()))







'''
# 친구 n명 r개의 라운드
# 점수 계산은 상근이와 친구 개개인을
# 2, 1, 0점

import sys
# a가 상근 b가 친구
def RSP_count(a, b):
    if a == 'R':
        if b == 'R':
            return 1
        elif b == 'S':
            return 2
        elif b == 'P':
            return 0
    elif a == 'S':
        if b == 'R':
            return 0
        elif b == 'S':
            return 1
        elif b == 'P':
            return 2
    elif a == 'P':
        if b == 'R':
            return 2
        elif b == 'S':
            return 0
        elif b == 'P':
            return 1

r = int(sys.stdin.readline())
sang = list(sys.stdin.readline().rstrip())
n = int(sys.stdin.readline())
friend = [list(sys.stdin.readline().rstrip()) for _ in range(n)]
RSP = ['R', 'S', 'P']

cnt = 0
cnt_max = 0

# 상근이가 친구들이랑 해서 나온 결과
for i in range(r):
    for j in friend:
        cnt += RSP_count(sang[i], j[i])

# 최댓값 찾기
for i in range(r):
    temp = [0, 0, 0]
    for j in range(n):
        for k in range(3):
            result = RSP_count(RSP[k], friend[j][i])
            temp[k] += result
    cnt_max += max(temp)

print(cnt)
print(cnt_max)
'''