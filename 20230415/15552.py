import sys

t = int(sys.stdin.readline())

for i in range(t):
    a, b = map(int, sys.stdin.readline().split())
    print(a+b)
    
#sys.stdin.readline() = input() 같은 기능 but 더 빠른 속도
#단 sys 라는 라이브러리에 있는 문법 => 처음에 import  sys를 해줘야함
