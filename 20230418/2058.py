'''
7개의 자연수중 짝수만 = if (숫자)%2=0 이면...
합과 최솟값 => sum / min
'''
n = int(input()) #테스트 케이스 개수

for i in range(n):
    nums = list(map(int, input().split()))
    n_list = [] #리스트 초기화 진행
    for j in nums:
        if j%2 == 0:
            n_list.append(j)
    if n_list:
        print(sum(n_list), end=' ')
        print(min(n_list))