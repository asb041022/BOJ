import sys

n = int(sys.stdin.readline())

for i in range (1, n+1, 1):
    for j in range (i):
        print("*", end="") #*들이 이어서 출력되도록
    print() #줄바꿈