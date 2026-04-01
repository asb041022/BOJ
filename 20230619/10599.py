import sys
input = sys.stdin.readline

while True:
    birth_s, birth_e, die_s, die_e = map(int, input().split())
    short = die_s - birth_e
    long = die_e - birth_s
    if birth_s == birth_e == die_s == die_e == 0:
        break
    print(short, long)