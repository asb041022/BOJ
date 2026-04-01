'''
가진 병수 / 발견한 병 수 / 새병으로 바꾸는데 필요한 병 수
몇개를 먹을 수 있나?
https://www.acmicpc.net/problem/5032
'''
a,b,c = map(int, input().split())

bottle1 = (a+b)//c
if bottle1 >=c:
    bottle2 = bottle1//c
print(bottle1+bottle2)