import sys

n = int(sys.stdin.readline())
max_prize = 0

for _ in range(n):
    dice = list(map(int, sys.stdin.readline().split()))
    dice.sort()
    
    current_prize = 0
    
    if dice[0] == dice[2]:
        current_prize = 10000 + dice[0] * 1000
    elif dice[0] == dice[1] or dice[1] == dice[2]:
        current_prize = 1000 + dice[1] * 100
    else:
        current_prize = dice[2] * 100
    
    if current_prize > max_prize:
        max_prize = current_prize

print(max_prize)