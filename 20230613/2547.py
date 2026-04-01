# time out
'''
import sys
input = sys.stdin.readline

t = int(input())
candys = []

for i in range(t):
    temp = input() #input blank
    n = int(input())
    
    total = 0
    
    for j in range(n):
        total = sum(candys)
    
    if total % n == 0:
        print("YES")
    else:
        print("NO")
'''

import sys
input = sys.stdin.readline

t = int(input())

for i in range(t):
    temp = input() #input blank
    n = int(input())
    
    total = 0
    
    for j in range(n):
        total += int(input())
    
    if total % n == 0:
        print("YES")
    else:
        print("NO")