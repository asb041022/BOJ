n, m = map(int, input().split())

nums = []
for i in range(1, n+1, 1):
    nums.append(i)    

for _ in range(m):
    i, j = map(int, input().split())
    



'''
N, M = map(int, input().split())
num =  [i for i in range(1, N+1)]
for _ in range(M):
    i, j = map(int, input().split())
    num = num[:i-1]+num[i-1:j][::-1]+num[j::]
for i in num:
    print(i, end=' ')
'''