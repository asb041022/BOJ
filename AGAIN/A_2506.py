'''
https://www.acmicpc.net/problem/2506
'''
# 0 = 틀림 / 1 = 맞음
n = int(input()) #문제수
score = list(map(int, input().split()))
o = 0

for i in range(n):
    if score[i] == 0:
        o += 0