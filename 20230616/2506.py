import sys
input = sys.stdin.readline

n = int(input())
nums = list(map(int, input().split()))

score = 0
s_score = 1

for i in range(n):
    if nums[i] == 1:
        score += s_score
        s_score += 1
    if nums[i] == 0:
        s_score = 1
print(score)