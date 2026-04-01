'''
테스트 케이스 n개를 입력받고
n만큼 정수들을 입력받은 후
n이 1이면 그대로
나눠지는 수가 1과 자기자신 외에 다른게 있으면 +1 
+1하지 않은 값이면 결과에 1을 추가
'''

n = int(input()) #n개의 테스트 케이스를 받고
nums = list(map(int, input().split())) #리스트로 받아서 각각 비교
result = 0


for i in nums: #리스트 개수만큼 비교를 할건데
    cnt = 0
    if i == 1: #만약 정수가 1이면 리스트에 추가하지 않고 그대로
        continue
    for j in range(2, i+1):
        if i % j == 0:
            cnt += 1
    if cnt == 1:
        result += 1
        
print(result)